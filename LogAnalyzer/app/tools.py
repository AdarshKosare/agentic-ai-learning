
# app/tools.py

def detect_error_type(log_text: str) -> dict:
    log_lower = log_text.lower()

    if "signal 11" in log_lower or "segmentation fault" in log_lower:
        return {
            "error_type": "segmentation_fault",
            "confidence": "high"
        }

    if "std::bad_alloc" in log_lower or "memory leak" in log_lower:
        return {
            "error_type": "memory_issue",
            "confidence": "medium"
        }

    if "race condition" in log_lower:
        return {
            "error_type": "race_condition",
            "confidence": "medium"
        }

    if "deadlock" in log_lower:
        return {
            "error_type": "deadlock",
            "confidence": "medium"
        }

    return {
        "error_type": "unknown",
        "confidence": "low"
    }


def suggest_root_cause(error_type: str) -> dict:
    causes = {
        "segmentation_fault": "Likely null pointer dereference, invalid memory access, or use-after-free.",
        "memory_issue": "Possible memory leak, large allocation, or missing deallocation.",
        "race_condition": "Concurrent access to shared resource without proper synchronization.",
        "deadlock": "Lock order inversion or threads waiting indefinitely on resources.",
        "unknown": "Unable to determine root cause from known patterns."
    }

    return {
        "root_cause": causes.get(error_type, "No root cause available.")
    }


def suggest_debug_steps(error_type: str) -> dict:
    steps = {
        "segmentation_fault": [
            "Run with AddressSanitizer enabled.",
            "Check for null pointer dereference.",
            "Inspect stack trace for invalid access."
        ],
        "memory_issue": [
            "Use Valgrind or memory profiler.",
            "Check object ownership and delete calls.",
            "Look for shared_ptr cycles."
        ],
        "race_condition": [
            "Check mutex protection around shared data.",
            "Review thread synchronization logic.",
            "Use ThreadSanitizer."
        ],
        "deadlock": [
            "Analyze lock acquisition order.",
            "Check for nested locks.",
            "Inspect thread dump."
        ],
        "unknown": [
            "Manually inspect full log.",
            "Reproduce issue with debug build.",
            "Increase logging verbosity."
        ]
    }

    return {
        "debug_steps": steps.get(error_type, [])
    }