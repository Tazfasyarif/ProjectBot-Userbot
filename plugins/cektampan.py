__MODULES__ = "Cektampan"
__HELP__ = """<blockquote>Command Help **cek tampan**</blockquote>
<blockquote expandable>--**Basic Commands**--

    ❖ **Check Fakta tampan**
        `{0}cektampan` (query)</blockquote>
<b>   {1}</b>
"""


from command import cektampan_cmd
from helpers import CMD

IS_PRO = True


@CMD.UBOT("cektampan")
async def _(client, message):
    return await cektampan_cmd(client, message)
