# Code sketch (COMPAS + AI Fairness 360)

import pandas as pd
from aif360.datasets import BinaryLabelDataset
from aif360.metrics import BinaryLabelDatasetMetric, ClassificationMetric
from aif360.algorithms.preprocessing import Reweighing

# Load COMPAS dataset (example path; adjust as needed)
data = pd.read_csv("compas.csv")

# Assume 'two_year_recid' is label (1 = reoffend), 'race' is sensitive attribute
protected_attribute = 'race'
label = 'two_year_recid'

dataset = BinaryLabelDataset(
    df=data,
    label_names=[label],
    protected_attribute_names=[protected_attribute],
    favorable_label=0,
    unfavorable_label=1
)

# Define privileged/unprivileged groups (e.g., Caucasian vs African-American)
privileged_groups = [{protected_attribute: 'Caucasian'}]
unprivileged_groups = [{protected_attribute: 'African-American'}]

metric = BinaryLabelDatasetMetric(dataset,
                                  privileged_groups=privileged_groups,
                                  unprivileged_groups=unprivileged_groups)

print("Mean difference in outcomes:", metric.mean_difference())
print("Disparate impact:", metric.disparate_impact)

# Example: apply reweighing to mitigate bias
rw = Reweighing(unprivileged_groups=unprivileged_groups,
                privileged_groups=privileged_groups)
dataset_transf = rw.fit_transform(dataset)
