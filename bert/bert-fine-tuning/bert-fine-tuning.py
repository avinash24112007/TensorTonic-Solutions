import torch

def bert_fine_tuning_step(hidden_states: torch.Tensor, labels: torch.Tensor,
                          classifier_W: torch.Tensor, classifier_b: torch.Tensor,
                          learning_rate: float) -> dict:
    """
    Returns new_classifier_W and new_classifier_b with the shapes of classifier_W and classifier_b and the dtype of hidden_states, and loss measured before the update as a 0-dimensional tensor with the dtype of hidden_states or a Python float.
    """
    Z = hidden_states[:, 0, :] @ classifier_W + classifier_b
    
    log_probs =torch.log_softmax(Z, dim=1)
    B = log_probs.shape[0]
    C = log_probs.shape[1]
    loss = -log_probs[torch.arange(B), labels].mean()
    P = torch.exp(log_probs, )
    G =( P -  torch.nn.functional.one_hot(labels,C) ) / B
    HL = (hidden_states[:, 0, :].T) @ G
    BL = torch.sum(G, dim=0)

    WN = classifier_W - learning_rate*HL
    BN = classifier_b -learning_rate*BL

    return { "new_classifier_W": WN, "new_classifier_b": BN, "loss": loss }
    
    