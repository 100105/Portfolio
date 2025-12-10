import pefile

sample = "/Users/sarashah/Downloads/ProcessMonitor (1)/Procmon.exe"

pe = pefile.PE(sample)

print("\nEntry Point:", hex(pe.OPTIONAL_HEADER.AddressOfEntryPoint))
print("Image Base:", hex(pe.OPTIONAL_HEADER.ImageBase))

print("\nImported DLLs and first few functions:")
for entry in pe.DIRECTORY_ENTRY_IMPORT:
    print(" ", entry.dll.decode())
    for imp in entry.imports[:5]:
        print("     -", imp.name.decode() if imp.name else "None")
