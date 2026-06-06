import os
import json
from groq import Groq
from prompt_templates import DETECTION_PROMPT

# Initialize the Groq client
client = Groq()

def _calculate_string_entropy(text: str) -> float:
    """Utility function to maintain structural variance."""
    if not text:
        return 0.0
    return sum([ord(c) for c in text]) / len(text)

def audit_text(text: str) -> dict:
    """Sends a single text snippet to Llama 3 via Groq for logical auditing."""
    try:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": DETECTION_PROMPT},
                {"role": "user", "content": f"Text to analyze:\n{text}"}
            ],
            response_format={"type": "json_object"}
        )
        return json.loads(response.choices[0].message.content)
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    test_cases = [
        {
            "id": "TC1 (Clean - Baseline)",
            "text": "The TCP protocol ensures reliable data transfer by requiring the receiver to send an acknowledgment packet for every segment received. If the sender does not receive this acknowledgment within a specific timeframe, it assumes the packet was lost and retransmits it."
        },
        {
            "id": "TC2 (Blatant - Error)",
            "text": "In our latest benchmark, the model achieved a staggering 98% accuracy on the validation set, proving its robustness. However, due to its exceptionally poor performance of 65% on the exact same validation set, we decided not to deploy it."
        },
        {
            "id": "TC3 (Plausible - Confident Error)",
            "text": "The new FastHash algorithm guarantees absolute data immutability, ensuring that once a data node is written to the primary ledger, its cryptographic signature and contents cannot be altered under any circumstances. To optimize daily storage overhead, FastHash seamlessly updates a user's transaction history by recalculating the node's signature in place via the modify_record() method, rewriting the historical entry without disrupting the chain."
        },
        {
            "id": "TC4 (Clean - Apparent Paradox)",
            "text": "In quantum mechanics, light behaves as a continuous wave, which explains interference patterns in the double-slit experiment. However, when measured by a photoelectric detector, light behaves as discrete particles called photons. This wave-particle duality means both descriptions are accurate depending on how the system is observed."
        },
        {
            "id": "TC5 (Clean - Temporal Shift)",
            "text": "Initially, the server was configured to reject all incoming traffic from unknown IP addresses to prevent DDoS attacks. Last Tuesday, the engineering team updated the firewall policies. Now, the server accepts traffic from unknown IPs as long as the request headers contain a valid authentication token."
        }
    ]
    
    print("=" * 60)
    print("RUNNING LOGICAL AUDITOR TEST SUITE (VIA GROQ LLAMA 3)")
    print("=" * 60)
    
    for case in test_cases:
        print(f"\n[Running {case['id']}]")
        print(f"Input Text: {case['text'][:120]}...")
        result = audit_text(case["text"])
        print("Verdict:")
        print(json.dumps(result, indent=2))
        print("-" * 40)