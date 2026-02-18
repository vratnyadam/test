import time
from github import Github, Auth

# Use your actual App ID
app_id = 2892694 

try:
    with open("testapp-m.2026-02-18.private-key.pem", "r", newline=None) as f:
    # with open("ica4aa-external-agent-deployment.2026-02-18.private-key2.pem", "r", newline=None) as f:
        private_key = f.read()

    # 1. Create Auth object
    auth = Auth.AppAuth(app_id, private_key)

    # 2. Define Installation ID
    INSTALLATION_ID = 110905449 

    # 3. Get the installation-specific token
    # If the error happens HERE, the Private Key or App ID is wrong.
    g = Github(auth=auth.get_installation_auth(INSTALLATION_ID))

    # 4. Test the connection (installation tokens cannot call /user)
    rate = g.get_rate_limit()
    print(
        "Installation auth OK | "
        f"core remaining: {rate.core.remaining}/{rate.core.limit}"
    )

except Exception as e:
    print(f"Error details: {e}")