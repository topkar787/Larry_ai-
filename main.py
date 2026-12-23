from tools.system_ops import open_app
from tools.notes import add_note, read_notes
from tools.status import get_system_status

print(get_system_status())
print(add_note("Finished writing Phase 2 tools."))
print(read_notes())
print(open_app("github"))