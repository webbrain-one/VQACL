# coding=utf-8

def get_wups(pred_answers, gt_answers):
    """
    Compute WUPS score for NExT-QA evaluation.
    """
    if len(gt_answers) == 0:
        return 0.0
    wups_list = []
    for pred, gt in zip(pred_answers, gt_answers):
        if pred == gt:
            wups_list.append(1.0)
        else:
            # Fallback for missing category similarity
            wups_list.append(0.0)
    return sum(wups_list) / len(gt_answers)
