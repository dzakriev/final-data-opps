import os

c = get_config()

c.JupyterHub.bind_url = "http://:8000"
c.JupyterHub.authenticator_class = "dummy"
c.DummyAuthenticator.password = os.getenv("JUPYTERHUB_ADMIN_PASSWORD", "admin")
c.Authenticator.admin_users = {os.getenv("JUPYTERHUB_ADMIN_USER", "admin")}
c.Authenticator.allowed_users = {os.getenv("JUPYTERHUB_ADMIN_USER", "admin")}
c.JupyterHub.spawner_class = "simple"
c.Spawner.default_url = "/lab"

c.JupyterHub.services = []
