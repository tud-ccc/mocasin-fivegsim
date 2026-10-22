#!/usr/bin/env python3

# Copyright (C) 2021 TU Dresden
# Licensed under the ISC license (see LICENSE.txt)
#
# Authors: Christian Menard

import hydra

from mocasin.tasks.simulate import simulate


@hydra.main(config_path="conf", config_name="fivegsim", version_base="1.3")
def main(cfg):
    simulate(cfg)


if __name__ == "__main__":
    main()
