import pandas as pd
from .synthetic import COLUMNS

def validate(data):
    if not set(COLUMNS).issubset(data.columns):
        raise ValueError('Missing required columns')
    if data[['intent_id','attempt','approved']].isna().any().any():
        raise ValueError('Missing intent, attempt or approval')
    if not pd.api.types.is_bool_dtype(data.approved) and not data.empty:
        raise ValueError('approved must be boolean')
    if data.duplicated(['intent_id','attempt']).any():
        raise ValueError('Duplicate attempts')
    for _, group in data.groupby('intent_id'):
        group = group.sort_values('attempt')
        if list(group.attempt) != list(range(1,len(group)+1)) or group.approved.iloc[:-1].any():
            raise ValueError('Invalid attempt sequence')
    return data

def ratio(a,b):
    return float(a/b) if b else 0.0

def summarize(data):
    d = validate(data)
    first = d[d.attempt == 1]
    recovered = d.groupby('intent_id').approved.any()
    retried = d.groupby('intent_id').size().gt(1)
    return {'intents':len(first),'attempts':len(d), 'attempt_approval_rate':ratio(d.approved.sum(),len(d)), 'first_attempt_approval_rate':ratio(first.approved.sum(),len(first)), 'eventual_approval_rate':ratio(recovered.sum(),len(first)), 'retry_recovery_rate':ratio((recovered & retried).sum(),retried.sum())}

def decline_breakdown(data):
    d = validate(data)
    return d.loc[~d.approved.astype(bool),'decline_reason'].value_counts().rename_axis('reason').reset_index(name='count')

def retry_breakdown(data):
    d = validate(data)
    return d.groupby('attempt').approved.agg(attempts='size', approvals='sum', approval_rate='mean').reset_index()
