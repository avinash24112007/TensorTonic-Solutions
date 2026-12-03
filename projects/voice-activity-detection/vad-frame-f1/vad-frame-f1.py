import torch


def precision_recall_f1(predicted: torch.Tensor, truth: torch.Tensor) -> dict:
    """
    Returns {"precision", "recall", "f1"} for frame-by-frame speech decisions, as Python floats.
    """
    TP = 0
    TN = 0
    FP = 0
    FN = 0

    for yt, yp in zip(truth, predicted):
        if (yt == yp == True):
            TP+=1
        elif (yt == yp == False):
            TN+=1
        elif(yt == True and yt != yp):
            FN+=1
        else:
            FP+=1
    if TP + FP == 0:
        P = 0
    else:
        P = TP / (TP + FP)
    if TP + FN ==0:
        R = 0
    else:
        R = TP / (TP + FN)
    if P+R== 0:
        
        return {"precision": P, "recall": R, "f1": 0}
    else:
        F1 = 2*P*R/ (P+R)

    return {"precision": P, "recall": R, "f1": F1}
    
