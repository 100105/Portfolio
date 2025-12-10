import yara

sample = "/Users/sarashah/Downloads/ProcessMonitor (1)/Procmon.exe"

rule_source = """
rule ContainsHTTP {
    strings:
        $s = "http"
    condition:
        $s
}
"""

rules = yara.compile(source=rule_source)
matches = rules.match(sample)
print("Matches:", matches)
