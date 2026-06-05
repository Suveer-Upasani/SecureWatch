import subprocess
import json
import os
import shutil

class TruffleHogRunner:
    def __init__(self):
        # Look for trufflehog binary in system PATH
        self.binary_path = shutil.which("trufflehog")
        if not self.binary_path:
            raise RuntimeError("TruffleHog binary not found in system PATH. Please install it.")

    def scan_file(self, file_path: str) -> list:
        """
        Scans a single local file using TruffleHog filesystem subcommand.
        Returns a structured list of findings.
        """
        if not os.path.exists(file_path):
            return []

        # Run TruffleHog on a specific file path
        # Using --no-verification for local structural discovery speed. Remove if live network verification is needed.
        cmd = [
            self.binary_path,
            "filesystem",
            file_path,
            "--json",
            "--no-verification" 
        ]

        try:
            process = subprocess.run(
                cmd,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                check=False # TruffleHog returns non-zero exit codes if secrets are found
            )
            
            findings = []
            
            # TruffleHog outputs NDJSON (Newline Delimited JSON). Parse line by line.
            if process.stdout:
                for line in process.stdout.strip().split("\n"):
                    if not line.strip():
                        continue
                    try:
                        data = json.loads(line)
                        # Extract critical components from deep nested schema
                        source_info = data.get("SourceMetadata", {}).get("Data", {}).get("Filesystem", {})
                        
                        finding = {
                            "file": source_info.get("file", os.path.basename(file_path)),
                            "detector": data.get("DetectorName", "Unknown"),
                            "verified": data.get("Verified", False),
                            "raw_line": data.get("Raw", "").strip(),
                            "decoder": data.get("DecoderName", "")
                        }
                        findings.append(finding)
                    except json.JSONDecodeError:
                        continue
            
            return findings

        except Exception as e:
            print(f"[Error] Failed to execute TruffleHog scanner: {e}")
            return []
