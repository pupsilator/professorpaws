import asyncio
from types import SimpleNamespace as Obj
from unittest.mock import AsyncMock
from tempfile import TemporaryDirectory
from pathlib import Path
import chat_live as chat
import db
import bot


async def run():
    with TemporaryDirectory() as tmp:
        db.DB_PATH = Path(tmp)/"test.db"
        db.init_db()
        q = Obj(from_user=Obj(id=77),message=Obj(chat=Obj(type="private")),answer=AsyncMock(),edit_message_text=AsyncMock())
        async def click(data):
            q.data=data
            await chat.click(Obj(callback_query=q),None)
            return q.edit_message_text.await_args.args[0]
        for k,d in chat.content.DIRECTIONS.items():
            await click("list:"+k+":0")
            await click("read:"+k+":0")
        await click("read:oge:0")
        for j,item in enumerate(chat.content.DIRECTIONS["oge"]["lessons"][0]["quiz"]):
            await click(f"quiz:oge:0:{j}")
            await click(f"pick:oge:0:{j}:{item['answer']}")
        assert db.count_all_completed_lessons(77)==1
        assert "автопродлением" in await click("read:oge:1")
        payment=Obj(currency="XTR",total_amount=149,invoice_payload="month|oge|77|1",telegram_payment_charge_id="demo")
        update=Obj(effective_user=q.from_user,effective_message=Obj(successful_payment=payment,reply_text=AsyncMock()))
        for _ in range(2):
            await bot.successful_payment(update,None)
        assert db.days_left(77)==30
        assert "Начать" in str((await click("read:oge:1"),q.edit_message_text.await_args))
        print("Chat checks passed")


if __name__=="__main__":
    asyncio.run(run())
