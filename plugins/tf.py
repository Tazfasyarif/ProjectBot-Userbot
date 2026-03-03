__MODULES__ = "tf"
__HELP__ = """<blockquote>Command Help **tf**</blockquote>
<blockquote expandable>--**Basic Commands**--

    ❖ **tf**
        `{0}tf` (query)</blockquote>
<b>   {1}</b>
"""


from command import tf_cmd
from helpers import CMD

IS_PRO = True


@CMD.UBOT("tf")
async def _(client, message):
    return await tf_cmd(client, message)
