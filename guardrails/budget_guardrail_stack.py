import os
from aws_cdk import Stack, aws_budgets as budgets
from constructs import Construct

class BudgetGuardrailStack(Stack):
    def __init__(self, scope: Construct, construct_id: str, **kwargs) -> None:
        super().__init__(scope, construct_id, **kwargs)

        raw_limit = (
            self.node.try_get_context("budget_limit_usd")
            or os.environ.get("BUDGET_LIMIT_USD")
            or "20"
        )
        budget_limit_usd = float(raw_limit)

        alert_email = (
            self.node.try_get_context("budget_alert_email")
            or os.environ.get("BUDGET_ALERT_EMAIL")
        )
        if not alert_email:
            raise ValueError(
                "Provide alert email via -c budget_alert_email=<email> or BUDGET_ALERT_EMAIL env var."
            )

        self.monthly_budget = budgets.CfnBudget(
            self,
            "MonthlyAccountBudget",
            budget=budgets.CfnBudget.BudgetDataProperty(
                budget_name="MonthlyAccountGuardrailBudget",
                budget_type="COST",
                time_unit="MONTHLY",
                budget_limit=budgets.CfnBudget.SpendProperty(
                    amount=budget_limit_usd,
                    unit="USD",
                ),
            ),
            notifications_with_subscribers=[
                budgets.CfnBudget.NotificationWithSubscribersProperty(
                    notification=budgets.CfnBudget.NotificationProperty(
                        comparison_operator="GREATER_THAN",
                        notification_type="ACTUAL",
                        threshold=80,
                        threshold_type="PERCENTAGE",
                    ),
                    subscribers=[
                        budgets.CfnBudget.SubscriberProperty(
                            address=alert_email,
                            subscription_type="EMAIL",
                        )
                    ],
                )
            ],
        )