__MODULES__ = "Cekwafat"
__HELP__ = """<blockquote>Command Help **cekwafat**</blockquote>
<blockquote expandable>--**Basic Commands**--

    ❖ **cekwafat**
        `{0}cekwafat` (query)</blockquote>
<b>   {1}</b>
"""


from command import cekwafat_cmd
from helpers import CMD

IS_PRO = True


@CMD.UBOT("cekwafat")
async def _(client, message):
    return await cekwafat_cmd(client, message)
