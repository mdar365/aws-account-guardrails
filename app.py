import os
import aws_cdk as cdk
from guardrails.budget_guardrail_stack import BudgetGuardrailStack

app = cdk.App()

account = (
    app.node.try_get_context("account")
    or os.environ.get("CDK_DEFAULT_ACCOUNT")
    or os.environ.get("AWS_ACCOUNT_ID")
)
region = (
    app.node.try_get_context("region")
    or os.environ.get("CDK_DEFAULT_REGION")
    or os.environ.get("AWS_REGION")
    or app.node.try_get_context("default_region")
    or "ap-southeast-2"
)

BudgetGuardrailStack(
    app,
    "BudgetGuardrailStack",
    env=cdk.Environment(account=account, region=region),
)

app.synth()
