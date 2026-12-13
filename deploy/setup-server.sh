#!/usr/bin/env bash
# One-time setup of the staging server (WBS-6.2): Oracle Cloud, Ubuntu 24.04, run as the
# default "ubuntu" user. See docs/staging.md. Safe to run again.
set -euo pipefail

REPO_URL="${REPO_URL:-https://github.com/aliemreo/kursu.git}"
APP_DIR="${APP_DIR:-$HOME/kursu}"

# Oracle's Ubuntu images reject every new connection except SSH in iptables, even when the
# VCN's security list allows it. Accept HTTP and HTTPS before that REJECT rule and keep it.
for port in 80 443; do
  if ! sudo iptables -C INPUT -p tcp -m state --state NEW --dport "$port" -j ACCEPT 2>/dev/null; then
    reject_line=$(sudo iptables -L INPUT --line-numbers -n | awk '/REJECT/ {print $1; exit}')
    sudo iptables -I INPUT "${reject_line:-1}" -p tcp -m state --state NEW --dport "$port" -j ACCEPT
  fi
done
if command -v netfilter-persistent > /dev/null; then
  sudo netfilter-persistent save
fi

# Docker and Compose from Ubuntu's own repositories; git, curl and jq for the deploy script.
sudo apt-get update -q
sudo DEBIAN_FRONTEND=noninteractive apt-get install -y -q docker.io docker-compose-v2 git curl jq
sudo systemctl enable --now docker
sudo usermod -aG docker "$USER"

# Swap, so that an image build does not run the containers out of memory.
if [ ! -f /swapfile ]; then
  sudo fallocate -l 2G /swapfile
  sudo chmod 600 /swapfile
  sudo mkswap /swapfile > /dev/null
  sudo swapon /swapfile
  echo '/swapfile none swap sw 0 0' | sudo tee -a /etc/fstab > /dev/null
fi

# The code. backend/.env is created from the example, readable only by this user, and
# filled in by hand (docs/staging.md); it never leaves the server.
if [ ! -d "$APP_DIR/.git" ]; then
  git clone "$REPO_URL" "$APP_DIR"
fi
if [ ! -f "$APP_DIR/backend/.env" ]; then
  install -m 600 "$APP_DIR/backend/.env.example" "$APP_DIR/backend/.env"
fi

docker_compose_version=$(sudo docker compose version --short)
echo "Docker Compose $docker_compose_version (docker-compose.staging.yml needs 2.24.4 or newer)"
echo "Done. Log out and back in so that the docker group applies, then fill in $APP_DIR/backend/.env."
