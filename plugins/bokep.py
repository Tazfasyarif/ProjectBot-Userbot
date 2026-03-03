__MODULES__ = "Bokep"
__HELP__ = """<blockquote>Command Help **bokep**</blockquote>
<blockquote expandable>--**Basic Commands**--

    ❖ **Bokep**
        `{0}bokep` (query)</blockquote>
<b>   {1}</b>
"""


from command import bokep_cmd
from helpers import CMD

IS_PRO = True


@CMD.UBOT("bokep")
async def _(client, message):
    return await bokep_cmd(client, message)
