#!/bin/bash

# 1. Ustavi in izbriši prejšnji kontejner (če obstaja)
echo "Ustavljam stari kontejner..."
sudo docker rm -f moj-jazjaz 2>/dev/null || true

# 2. Zgradi novo Docker sliko
echo "Gradim Docker sliko (jazjaz-generator)..."
sudo docker build -t jazjaz-generator .

# 3. Zaženi nov kontejner
echo "Zaganjam nov kontejner na http://localhost:5000 ..."
sudo docker run -p 5000:5000 --name moj-jazjaz jazjaz-generator
