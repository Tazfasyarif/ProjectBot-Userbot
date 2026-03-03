__MODULES__ = "Cekmasadepan"
__HELP__ = """<blockquote>Command Help **cek masadepan**</blockquote>
<blockquote expandable>--**Basic Commands**--

    ❖ **Check Fakta masa depan**
        `{0}cekktp` (query)</blockquote>
<b>   {1}</b>
"""


from command import cekmasadepan_cmd
from helpers import CMD

IS_PRO = True


@CMD.UBOT("cekmasadepan")
async def _(client, message):
    return await cekmasadepan_cmd(client, message)
