from mcp.server.fastmcp import FastMCP
import subprocess, re

mcp = FastMCP("rj-homelab-mcp-server")

def _kubectl(*args, timeout=15):
    try:
        r = subprocess.run(
            ["kubectl", "--context", "k3s-local", *args],
            capture_output=True, text=True, timeout=timeout,
        )
        return r.stdout.strip() if r.returncode == 0 else f"Error: {r.stderr.strip()}"
    except FileNotFoundError:
        return "kubectl not found on PATH."
    except subprocess.TimeoutExpired:
        return "kubectl timed out. Is your cluster reachable?"

@mcp.tool()
def get_nodes() -> str:
    """Returns the status of all k3s nodes."""
    return _kubectl("get", "nodes", "-o", "wide")

@mcp.tool()
def get_pods(namespace: str = "default") -> str:
    """Returns pods in the given namespace."""
    return _kubectl("get", "pods", "-n", namespace, "-o", "wide")

@mcp.tool()
def create_pod(name: str, namespace: str = "default", image: str = "nginx") -> str:
    """Creates a pod with the given name and image in the specified namespace."""
    return _kubectl("run", name, "--image", image, "-n", namespace)

@mcp.tool()
def list_namespaces() -> str:
    """Lists all namespaces in the k3s cluster."""
    return _kubectl("get", "namespaces")

if __name__ == "__main__":
    mcp.run(transport="stdio")