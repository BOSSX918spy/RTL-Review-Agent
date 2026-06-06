RULE_DB = {
    "LATCH": {
        "severity": "HIGH",
        "score_penalty": 20,
        "risk": "Unintended storage element"
    },

    "WIDTH": {
        "severity": "MEDIUM",
        "score_penalty": 10,
        "risk": "Data truncation or extension"
    },

    "UNUSEDSIGNAL": {
        "severity": "LOW",
        "score_penalty": 5,
        "risk": "Dead logic"
    },

    "UNDRIVEN": {
        "severity": "HIGH",
        "score_penalty": 20,
        "risk": "Unknown hardware behavior"
    },

    "MULTIDRIVEN": {
        "severity": "HIGH",
        "score_penalty": 25,
        "risk": "Multiple hardware drivers"
    }
}