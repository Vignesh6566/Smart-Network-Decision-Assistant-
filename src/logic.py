def analyze_network(bandwidth, latency, devices, usage_type):
    """
    Analyzes network conditions based on user input and returns quality status and recommendations.
    
    :param bandwidth: Bandwidth in Mbps
    :param latency: Latency in ms
    :param devices: Number of connected devices
    :param usage_type: String (Gaming, Streaming, Browsing, Video Call)
    :return: dict(status, recommendations)
    """
    recommendations = []
    
    # Calculate bandwidth per device
    effective_bandwidth = bandwidth / max(1, devices)
    
    # Base Status Check
    status = "Good"
    
    # Latency Check
    if latency > 100:
        status = "Poor"
        recommendations.append("High latency (>100ms) detected. This will cause significant lag in real-time activities.")
    elif latency > 50:
        status = "Moderate"
        recommendations.append("Moderate latency detected. You may experience slight delays in gaming or video calls.")
    
    # Bandwidth Check
    if bandwidth < 20:
        status = "Poor"
        recommendations.append("Low overall bandwidth (<20 Mbps). High-quality streaming or heavy downloads are not recommended.")
    elif effective_bandwidth < 5:
        if status != "Poor": status = "Moderate"
        recommendations.append(f"Network congestion alert: Only {effective_bandwidth:.1f} Mbps available per device. Reduce connected devices.")
    elif effective_bandwidth > 20 and latency < 30:
        # High quality potential
        pass

    # Specific Usage Check
    if usage_type == "Gaming":
        if latency > 50:
            recommendations.append("Gaming requires low latency. Try switching to a wired (Ethernet) connection.")
        if bandwidth < 10:
            recommendations.append("Gaming downloads/updates might be slow with current bandwidth.")
    
    elif usage_type == "Streaming":
        if effective_bandwidth < 15:
            recommendations.append("Consider reducing streaming quality to 720p to avoid buffering.")
        if bandwidth < 25:
            recommendations.append("4K/Ultra HD streaming normally requires at least 25 Mbps.")

    elif usage_type == "Video Call":
        if latency > 80:
            recommendations.append("Unstable connection for video conferencing. Move closer to the router.")
        if effective_bandwidth < 3:
            recommendations.append("Bandwidth is too low for high-definition video calls.")

    elif usage_type == "Browsing":
        if bandwidth < 5:
            recommendations.append("Even simple browsing may feel slow at these speeds.")

    # General Recommendations
    if devices > 5 and bandwidth < 100:
        recommendations.append("Large number of devices for this bandwidth. Consider a router with MU-MIMO support.")
    
    if status == "Good" and not recommendations:
        recommendations.append("Your network is performing optimally for your current usage.")
    elif status == "Good":
        recommendations.append("Overall network health is great, but keep an eye on background downloads.")

    # Final cleanup of results
    if not recommendations:
        recommendations.append("Your network is stable. Enjoy your activities!")

    return {
        "status": status,
        "recommendations": list(set(recommendations))  # Unique recommendations
    }
