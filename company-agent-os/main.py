import time

from src.agent.analyze import analyze
from src.agent.decide import decide
from src.agent.notify import send_to_n8n
from src.agent.observe import load_history, observe_metrics
from src.agent.report import generate_report


def main() -> None:
    print("=" * 60)
    print("🤖 Company Agent OS Started")
    print("=" * 60)

    while True:
        observe_metrics()
        history = load_history()
        latest = history[-1]

        analysis = analyze(history)
        decision = decide(analysis)
        report = generate_report(latest, analysis, decision)

        if decision["requires_human_approval"]:
            send_to_n8n(latest, analysis, decision, report)
            print("\n📨 Sent report to n8n.")

        print("\n📊 Latest Observation")
        print("-" * 60)
        print(f"Revenue: {latest['revenue']}")
        print(f"Subscriptions: {latest['subscriptions']}")
        print(f"Churn: {latest['churn_rate']}")
        print(f"Trial Conversion: {latest['trial_conversion']}")
        print(f"CAC: {latest['cac']}")
        print(f"Crashes: {latest['crashes']}")
        print(f"Active Users: {latest.get('active_users')}")
        print(f"Payment Failures: {latest.get('payment_failures')}")
        print(f"Active Incident: {latest.get('active_incident')}")

        print("\n🧠 Analysis")
        print("-" * 60)
        print(f"Risk: {analysis['risk']}")
        print(f"Risk Score: {analysis['risk_score']}/100")
        print(f"Confidence: {analysis['confidence']}%")
        print(f"Trend Type: {analysis['trend_type']}")
        print(f"Predicted Next Revenue: {analysis['predicted_next_revenue']}")
        print(f"Possible Root Cause: {analysis['root_cause']}")

        print("\nSignals:")
        for signal in analysis["signals"]:
            print(f"- {signal}")

        print(f"\nRevenue Change: {analysis.get('revenue_change_percent')}%")
        print(f"Reason: {analysis['reason']}")

        print("\n🤖 Decision")
        print("-" * 60)
        print(f"Action: {decision['action']}")
        print(f"Priority: {decision['priority']}")
        print(f"Approval Required: {decision['requires_human_approval']}")
        print(decision["message"])

        print("\n📝 Report")
        print("-" * 60)
        print(report)

        print("\nSleeping for 10 seconds...")
        print("=" * 60)

        time.sleep(10)


if __name__ == "__main__":
    main()