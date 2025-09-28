# 起動時に実行するスクリプト
# . /app/.devcontainer/begin-work-kd.sh
export AWS_PROFILE=dice-kd-dev

echo "Starting AWS SSO login..."
aws sso login --profile $AWS_PROFILE
echo "sso login --profile $AWS_PROFILE complete"

# AWS アカウント ID とリージョンを取得して環境変数に設定
CDK_DEFAULT_ACCOUNT=$(aws sts get-caller-identity --query Account --output text --profile $AWS_PROFILE)
CDK_DEFAULT_REGION=$(aws configure get region --profile $AWS_PROFILE)

export CDK_DEFAULT_ACCOUNT
export CDK_DEFAULT_REGION

echo "CDK_DEFAULT_ACCOUNT set to $CDK_DEFAULT_ACCOUNT"
echo "CDK_DEFAULT_REGION set to $CDK_DEFAULT_REGION"
