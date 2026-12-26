"""One birth attempt, as a child process.

The Step 1 runner spawns this per attempt so the parent can watch
the record grow while the birth runs (the runner polls the
individual's history file and reports each new record as it lands
— a wait that shows its state, in the record's own terms).

Prints one machine line last:
  SEALED <json summary>   or   FAILED <error>
Exit code 0 on a seal, 1 otherwise.
"""
import json
import os
import sys
import traceback

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from step1_main import RawLane  # noqa: E402


def main():
    individual, budget_path = sys.argv[1], sys.argv[2]
    from dl import birth as birth_mod
    from dl import birth_fixtures, config
    voice = RawLane(config.NVIDIA_BASE, "NVIDIA_API_KEY",
                    "qwen/qwen4-35b-a3b", "nvidia",
                    extra={"chat_template_kwargs":
                           {"enable_thinking": False}})
    try:
        summary = birth_mod.run_birth(
            individual, birth_fixtures.CREATOR_A, voice,
            app_version="0.2.0-step1test")
        print("SEALED " + json.dumps(summary))
        return 0
    except Exception as e:
        print("FAILED %s" % (str(e)[:300],))
        traceback.print_exc(limit=2)
        return 1


if __name__ == "__main__":
    sys.exit(main())
