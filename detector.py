# ==========================================
# detector.py
# Intrusion Detection Module
# ==========================================

def detect_packet(source_ip):
    """
    Detect whether source IP is Internal or External.
    Returns:
        Normal -> Internal IP
        Alert  -> External IP
    """

    if (
        source_ip.startswith("192.168.")
        or source_ip.startswith("10.")
        or source_ip.startswith("172.")
    ):
        return "Normal"

    return "Alert"