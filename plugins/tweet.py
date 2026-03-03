__MODULES__ = "Tweet"
__HELP__ = """<blockquote>Command Help **tweet**</blockquote>
<blockquote expandable>--**Basic Commands**--

    ❖ **tweet**
        `{0}tweet` (query)</blockquote>
<b>   {1}</b>
"""


from command import tweet_cmd
from helpers import CMD

IS_PRO = True


@CMD.UBOT("tweet")
async def _(client, message):
    return await tweet_cmd(client, message)
