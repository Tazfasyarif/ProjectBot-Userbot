__MODULES__ = "Cekfisik"
__HELP__ = """<blockquote>Command Help **cekfisik**</blockquote>
<blockquote expandable>--**Basic Commands**--

    ❖ **cekfisik**
        `{0}cekfisik` (query)</blockquote>
<b>   {1}</b>
"""


from command import cekfisik_cmd
from helpers import CMD

IS_PRO = True


@CMD.UBOT("cekfisik")
async def _(client, message):
    return await cekfisik_cmd(client, message)
