# Write a python script to get the pod health status

from kubernetes import client, config

config.load_kube_config()

v1 = client.CoreV1Api()

pods = v1.list_pod_for_all_namespaces()

for pod in pods.items:
    name = pod.metadata.name
    namespace = pod.metadata.namespace
    status = pod.status.phase

    print(f"Namespace: {namespace}, Pod: {name}, Status: {status}")
