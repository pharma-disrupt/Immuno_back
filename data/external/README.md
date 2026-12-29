# External / public reference data

Every public dataset gets a fetch script (`fetch_<name>.sh` or `.py`) that downloads it
reproducibly (URL + version + checksum). Small reference files may be committed
directly; anything large is DVC-managed (`dvc add data/external/<name>` — still script
the fetch).
