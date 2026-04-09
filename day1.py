def evaluate_performance(actual, target):
    achievement = (actual / target) * 100
    if achievement >= 100:
        print(f"✅ On target: {achievement:.1f}%")
    elif achievement >= 80:
        print(f"⚠️ Below target: {achievement:.1f}%")
    else:
        print(f"❌ Significantly off: {achievement:.1f}%")

evaluate_performance(143000, 120000)
evaluate_performance(85000, 120000)
evaluate_performance(55000, 120000)
evaluate_performance(100000, 120000)