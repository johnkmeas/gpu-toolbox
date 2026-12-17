#!/bin/bash
# Container start: let in the SSH key RunPod passes as PUBLIC_KEY, start sshd, then stay up until the pod is deleted.
set -e
mkdir -p /root/.ssh /run/sshd
chmod 700 /root/.ssh
if [ -n "${PUBLIC_KEY:-}" ]; then
  echo "$PUBLIC_KEY" >> /root/.ssh/authorized_keys
  chmod 600 /root/.ssh/authorized_keys
fi
ssh-keygen -A >/dev/null
/usr/sbin/sshd
echo "gpu-toolbox ready: $(cat /opt/toolbox-version 2>/dev/null)"
exec sleep infinity
