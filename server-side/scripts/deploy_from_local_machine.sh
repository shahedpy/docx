#!/bin/bash
cd /media/shahed/data/projects/web-apps/tiger-one
git checkout main
git pull
git checkout release
git merge main
git push
git checkout main
ssh tpluser@one.rhd.gov.bd "cd /opt/scripts/ && ./one_rhd_deployment.sh"
