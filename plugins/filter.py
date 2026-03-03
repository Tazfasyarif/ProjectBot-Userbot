__MODULES__ = "Filter"
__HELP__ = """<blockquote>Command Help <b>filter</b></blockquote>
<blockquote expandable>
-- <b>Filter Commands</b> --

❖ <b>Add Filter</b>
    <code>{0}addfilter kata|balasan</code>

❖ <b>Delete Filter</b>
    <code>{0}delfilter kata</code>

❖ <b>List Filter</b>
    <code>{0}listfilter</code>

<i>Auto reply aktif di semua grup & private.</i>
</blockquote>
<b>   {1}</b>
"""

from command.filter_command import (
    addfilter_cmd,
    delfilter_cmd,
    listfilter_cmd,
)

from helpers import CMD

IS_PRO = True

@CMD.UBOT("addfilter")
async def _(client, message):
    await addfilter_cmd(client, message)

@CMD.UBOT("delfilter")
async def _(client, message):
    await delfilter_cmd(client, message)

@CMD.UBOT("listfilter")
async def _(client, message):
    await listfilter_cmd(client, message)
