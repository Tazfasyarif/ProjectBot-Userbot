__MODULES__ = "Spy"

__HELP__ = """<blockquote>Command Help **Spy**</blockquote>
<blockquote expandable>--**Basic Commands**--

    ❖ **Curi PAP sekali lihat / timer**
        `{0}spy` atau `{0}curi` (reply media)</blockquote>
<b>   {1}</b>
"""


from command import spy_cmd
from helpers import CMD

IS_PRO = True


@CMD.UBOT("spy|curi")
async def _(client, message):
    return await spy_cmd(client, message)
