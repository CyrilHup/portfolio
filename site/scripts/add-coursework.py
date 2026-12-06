from pathlib import Path
root=Path(__file__).resolve().parents[2]
page=root/'site/dist/index.html'
text=page.read_text(encoding='utf-8')
old='</dd></div></dl></div></section>'
new='</dd></div></dl><details class="coursework"><summary>Coursework: GPU training</summary><div class="detail-copy"><p>For a POSTECH deep-learning lab, I completed a supplied training framework with DDP process setup, model wrapping, distributed data sampling, and DALI preprocessing and loading. The report records checks on one GPU; it does not establish multi-GPU scaling.</p><p><a href="https://github.com/CyrilHup/lab4_deeplearningimplementation">View coursework source</a></p></div></details></div></section>'
assert text.count(old)==1
text=text.replace(old,new)
text=text.replace('External replication remains open.','The owner processes share a GPU, and recovery assumes that the controller survives. External replication remains open.',1)
page.write_text(text,encoding='utf-8')
review=root/'PROJECT_REVIEW.md'
text=review.read_text(encoding='utf-8')
old='| POSTECH DDP/DALI lab | The personal and course-org `handler/DDP/train.py` have the same Git blob SHA. This does not establish who originally authored it. The user clarified ownership of their projects; a question identifying this exact lab remains pending. | Confirm which repository the user meant, then show their implementation and profiling evidence. Do not infer someone else’s authorship from matching files. |'
new='| POSTECH DDP/DALI lab | User-confirmed coursework on a supplied framework. The brief assigns process launch/setup/teardown, model wrapping, distributed loading, and DALI pipeline/loader implementation. Included as a skills/coursework note, not a full featured project. | Preserve attribution. The report records successful one-GPU checks and an expected two-GPU failure on a one-GPU machine; demonstrate an actual multi-GPU run before claiming scaling. |'
assert old in text
text=text.replace(old,new)
text+='''
## POSTECH assignment clarification

The user confirmed that the main framework was supplied and that they completed the assigned questions. The brief is `C:\\Users\\cyril\\OneDrive\\Documents\\01_Etudes\\Postech_Echange_Coree\\Cours\\Deep_learning\\labs\\W4_DDP_DALI_Training.pptx`, especially slides 10–29.

- P0: fix the launch/Nsight command and profile DataParallel.
- P1–P5: spawn one DDP process per GPU, initialize TCP/NCCL and bind the device, destroy the process group, wrap the model, and shard CIFAR inputs through `DistributedSampler`.
- P6–P7: implement the DALI `CifarPipeline` and expose its loader.
- Follow-up requirements: run the supplied cluster jobs, inspect Nsight/utilization and compare approaches; these requirements are not by themselves evidence of completed cluster measurements.

The local implementation report (`...\\CSED490F_DDP_DALI_Training-main\\CSED490F_DDP_DALI_Training-main\\report.tex`, sections around lines 315–545) reports all assigned implementation checks passed on one GPU. It records that a two-GPU local test failed because the RTX 3060 Laptop environment exposes one GPU. Neither that record nor the portfolio review establishes a distributed performance improvement. Matching personal/course source files was not a valid basis for attributing them to someone else.
'''
review.write_text(text,encoding='utf-8')
css=root/'site/dist/styles.css'
with css.open('a',encoding='utf-8') as file:file.write('\n.coursework{margin-top:24px}\n')
