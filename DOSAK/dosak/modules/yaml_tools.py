import yaml
import json
import re

def _resolve_path(data, path_string):
    keys = path_string.split('.')
    current = data
    
    for key in keys:
        match = re.match(r"(\w+)\[(\d+)\]", key)
        if match:
            list_name = match.group(1)
            index = int(match.group(2))
            current = current[list_name]
            current = current[index]
        else:
            current = current[key]
            
    return current

def get_value(args):
    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
            
        value = _resolve_path(data, args.key)
        
        # If the result is a dictionary or list, print it as YAML
        if isinstance(value, (dict, list)):
            print(yaml.dump(value, default_flow_style=False).strip())
        else:
            print(value)
        return 0
        
    except FileNotFoundError:
        print(f"File not found: {args.file}")
        return 1
    except KeyError:
        print(f"Key '{args.key}' not found in {args.file}")
        return 1
    except IndexError:
        print(f"List index out of bounds in '{args.key}'")
        return 1
    except yaml.YAMLError as e:
        print(f"YAML syntax error: {e}")
        return 1

def convert(args):
    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
            
        if args.to == 'json':
            print(json.dumps(data, indent=2))
        elif args.to == 'yaml':
            print(yaml.dump(data, default_flow_style=False))
            
        return 0
    except FileNotFoundError:
        print(f"File not found: {args.file}")
        return 1
    except yaml.YAMLError as e:
        print(f"YAML syntax error: {e}")
        return 1

def lint(args):
    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            yaml.safe_load(f)
        print(f"{args.file} is valid YAML.")
        return 0
    except FileNotFoundError:
        print(f"File not found: {args.file}")
        return 1
    except yaml.YAMLError as e:
        print(f"Syntax error in {args.file}:\n{e}")
        return 1

def set_value(args):
    try:
        with open(args.file, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
            
        keys = args.key.split('.')
        current = data
        
        # Traverse to the parent of the target key
        for key in keys[:-1]:
            match = re.match(r"(\w+)\[(\d+)\]", key)
            if match:
                current = current[match.group(1)][int(match.group(2))]
            else:
                current = current[key]
                
        # Handle the final key (which might have an index)
        last_key = keys[-1]
        match = re.match(r"(\w+)\[(\d+)\]", last_key)
        
        if match:
            list_name = match.group(1)
            index = int(match.group(2))
            
            # Try to cast the new value to int/float/bool if possible
            new_val = _cast_value(args.value)
            current[list_name][index] = new_val
        else:
            new_val = _cast_value(args.value)
            current[last_key] = new_val

        # Write back to file
        with open(args.file, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, default_flow_style=False, sort_keys=False)
            
        print(f"Updated {args.key} to '{args.value}' in {args.file}")
        return 0
        
    except FileNotFoundError:
        print(f"File not found: {args.file}")
        return 1
    except KeyError:
        print(f"Key '{args.key}' not found.")
        return 1
    except Exception as e:
        print(f"Error updating file: {e}")
        return 1

def _cast_value(val_string):
    if val_string.lower() == 'true': return True
    if val_string.lower() == 'false': return False
    try:
        return int(val_string)
    except ValueError:
        pass
    try:
        return float(val_string)
    except ValueError:
        pass
    return val_string