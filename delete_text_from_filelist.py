import os

val_files = []
with open('/net/scratch/people/plgpakrol/tacotron2/filelists/ljs_audio_text_test_filelist.txt', 'r') as f:
  for line in f:
    file_id = line.split('|')[0]
    val_files.append(file_id)
with open('test_files.txt', 'w') as f:
    for tf in val_files:
        f.write("{}\n".format(tf))