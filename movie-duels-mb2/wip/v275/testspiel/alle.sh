#!/bin/bash
# alle.sh: alle Ablaeufe von G75, drei zugleich
cd $(dirname $0); one() { I=$1; shift; for m in $*; do timeout 260 ./run.sh $I $m ${SEK:-240}; done; }
one 1 ${A:-scout1 scout2 scout3 scout4 scout4b elite4} & one 2 ${B:-elite1 elite2 elite3 moff1} & one 3 ${C:-flotte1 flotte2 flotte3 flotte4} & wait
