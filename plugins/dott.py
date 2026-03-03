__MODULES__ = "Dott"

__HELP__ = """<blockquote>Command Help **Dott**</blockquote>
<blockquote expandable>--**Basic Commands**--

    ❖ **Ambil media dari link Telegram**
        `{0}dott <link>`</blockquote>
<b>   {1}</b>
"""

from command import dott_cmd
from helpers import CMD

IS_PRO = True


@CMD.UBOT("dott")
async def _(client, message):
    return await dott_cmd(client, message)
