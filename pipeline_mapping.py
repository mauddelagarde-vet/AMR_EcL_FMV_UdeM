#!/usr/bin/python
import os
import sys
import re
######
fics = os.listdir('/home/maud83/projects/def-maud83/maud83/ETEC_STECF18')
for f in fics:
	if '_R1' in f:
		name = re.sub(r'\fastq.gz$', '', f)
		base = re.sub(r'_R', '', name)
		#######
		untrimmed1 = 'fastq/' + f
		untrimmed2 = re.sub(r'_R1', '_R2', untrimmed1)
		trimmed1 = 'trimmed/'+ name + '_trimmed.fastq'
		trimmed2 =  re.sub(r'_R1', '_R2', trimmed1)
		rejected1 = 'rejected/'+ name + '.rejected.fastq'
		rejected2 = re.sub(r'_R1', '_R2', rejected1)
		command_line = 'java -jar $EBROOTTRIMMOMATIC/trimmomatic-0.39.jar PE -threads 8 -quiet ' + \
			untrimmed1 + ' ' + untrimmed2 + ' ' \
			+ trimmed1 + ' ' + rejected1 + ' ' \
			+ trimmed2 + ' ' + rejected2 + ' ' \
			+ 'SLIDINGWINDOW:4:20'
		print(f'######\n\n{base}\n\n\ttrimmomatic')
		os.system(command_line)
		#######
		ref_strain = 'ref/genomeecolik12MG1655.fna'
		sam = 'sam/' + base + '.sam'
		command_line = 'bwa mem ' + ref_strain + ' ' + trimmed1 + ' ' + trimmed2 + ' > ' + sam
		print('\tbwa')
		os.system(command_line)
		######
		bam = 'bam/' + base + '.bam'
		command_line = 'samtools view -S -b ' + sam + ' > ' + bam
		###print('\ttrimmomatic')
		os.system(command_line)
		######
		sorted_bam = 'sorted_bam/' + base + '.sorted.bam'
		command_line = 'samtools sort -o ' + sorted_bam + ' ' + bam
		print('\tsamtools sort')
		os.system(command_line)
		######
		vcf = 'vcf/' + base + '.vcf'
		command_line = 'freebayes -f ' + ref_strain + ' ' + sorted_bam + ' > ' + vcf
		print('\tfreebayes')
		os.system(command_line)
		#####
		filtered_vcf = 'filtered_vcf/' + base 
		command_line = 'vcftools --vcf ' + vcf + ' --minQ 20 --recode --recode-INFO-all --out ' + filtered_vcf
		print('\tvcftool')
		os.system(command_line)
		######
		input = 'filtered_vcf/' + base  + '.recode.vcf'
		command_line = 'gatk IndexFeatureFile -I ' + input
		print('\tgatk IndexFeatureFile')
		os.system(command_line)
		#####
		final_fasta = 'final_fasta/' + base + '.fna'
		command_line = 'gatk FastaAlternateReferenceMaker -O ' + final_fasta + ' -R  ref/genomeecolik12MG1655.fna -V ' + input  
		print('\tgatk IndexFeatureFile')
		os.system(command_line)
                #####
		print('\tFinal fasta rename')
		command_line  = 'sed -i ' + "\'s/>.*/>" + base + "/' " + final_fasta
		os.system(command_line)
