def mean(data):
    if len(data) == 0:
        raise ValueError("mean is undefine for an empty database.")
    
    total_sum= sum(data)
    count= len(data)
    return total_sum / count 