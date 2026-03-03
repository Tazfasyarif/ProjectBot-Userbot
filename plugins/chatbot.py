from command import chatbot_cmd
from helpers import CMD

__MODULES__ = "Chatbot"
__HELP__ = """<blockquote>Command Help <b>Chatbot</b></blockquote>

<blockquote expandable>      <u><b>Turn on chatbot</b></u>
        <code>{0}chatbot on</code>

    <u><b>Turn off chatbot</b></u>
        <code>{0}chatbot off</code>

    <u><b>You can set role chatbot</b></u>
        <code>{0}chatbot role</code> (tipe)

    <u><b>You can see the chatbot status</b></u>
        <code>{0}chatbot status</code></blockquote>

<b>   {1}</b>
"""

IS_PRO = True

@CMD.UBOT("chatbot")
async def _(client, message):
    return await chatbot_cmd(client, message)


