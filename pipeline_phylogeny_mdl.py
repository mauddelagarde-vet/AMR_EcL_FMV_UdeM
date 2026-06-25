#!/usr/bin/python
import os
import sys
import re

######
command_line = 'perl Fasta2Phylip.pl snp_matrix.fasta All.ali.phy'
os.system(command_line)
######
command_line = 'iqtree2 -T 4 -s All.ali.phy -B 1000'
os.system(command_line)
