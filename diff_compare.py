import yaml

# Updated function to load all documents from a file
def load_yaml(filepath):
    """Loads all YAML documents from a file and returns them as a list."""
    with open(filepath, 'r') as f:
        return list(yaml.safe_load_all(f))

# The rest of your comparison logic would then operate on the list of documents.
# For example, if you are comparing two multi-document files:
yaml_data1 = load_yaml('template_old.yaml')
yaml_data2 = load_yaml('template.yaml')

# Now you can compare the lists of documents
# For example, by using a deep comparison library like DeepDiff
from deepdiff import DeepDiff

# DeepDiff can compare lists of objects, ignoring order if you specify
diff = DeepDiff(yaml_data1, yaml_data2, ignore_order=True)

if not diff:
    print("The YAMLs are identical (ignoring list and key order).")
else:
    print(f"The YAMLs are different. Differences: {diff}")