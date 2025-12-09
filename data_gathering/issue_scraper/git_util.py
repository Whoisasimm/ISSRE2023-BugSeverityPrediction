import os
import subprocess
import pandas as pd
import config

DEFECTS4J_BIN = r"D:\defects4j-master\framework\bin"  # Update this path if your defects4j is elsewhere

def get_bugs_jar_all_branches(project_name):
    path = os.path.join(config.BUGS_JAR_FOLDER, project_name)
    print("DEBUG: Directory you're using for bugs-jar branches:", path)
    if not os.path.isdir(path):
        raise Exception(f"Directory does not exist: {path}")
    result = subprocess.run(['git', 'branch', '-a'], cwd=path, stdout=subprocess.PIPE)
    branches_name = result.stdout.decode("utf-8").strip().split("\n")
    filtered_branches_name = []
    for branch_name in branches_name:
        if "remotes/origin/bugs-dot-jar" in branch_name:
            filtered_branches_name.append(branch_name.strip())
    return filtered_branches_name

def get_project_urls(project_name):
    cmd = f'./defects4j query -p {project_name} -q report.url'
    result = subprocess.run(
        ['bash', '-c', cmd],
        cwd=DEFECTS4J_BIN,
        stdout=subprocess.PIPE,
        text=True
    )
    return result.stdout.strip().split("\n")

def get_project_ids(project_name):
    cmd = f'./defects4j query -p {project_name}'
    result = subprocess.run(
        ['bash', '-c', cmd],
        cwd=DEFECTS4J_BIN,
        stdout=subprocess.PIPE,
        text=True
    )
    return result.stdout.strip().split("\n")

def checkout_project(project_name, version, output):
    cmd = f'./defects4j checkout -p {project_name} -v {version} -w "{output}"'
    result = subprocess.run(
        ['bash', '-c', cmd],
        cwd=DEFECTS4J_BIN,
        stdout=subprocess.PIPE,
        text=True
    )
    return result.returncode

def get_buggy_files(directory):
    cmd = './defects4j export -p classes.modified'
    result = subprocess.run(
        ['bash', '-c', cmd],
        cwd=directory,
        stdout=subprocess.PIPE,
        text=True
    )
    return result.stdout.strip().split("\n")

def compile_project(directory):
    os.environ["JAVA_HOME"] = "/usr/lib/jvm/java-8-openjdk-amd64"
    cmd = './defects4j compile'
    result = subprocess.run(
        ['bash', '-c', cmd],
        cwd=directory,
        stdout=subprocess.PIPE,
        text=True
    )
    return result.returncode

def get_project_target(directory):
    cmd = './defects4j export -p dir.bin.classes'
    result = subprocess.run(
        ['bash', '-c', cmd],
        cwd=directory,
        stdout=subprocess.PIPE,
        text=True
    )
    return result.stdout.strip().split("\n")[0]

def get_project_classpath(directory):
    cmd = './defects4j export -p cp.compile'
    result = subprocess.run(
        ['bash', '-c', cmd],
        cwd=directory,
        stdout=subprocess.PIPE,
        text=True
    )
    return result.stdout.strip()

def get_src_classes(base_directory):
    cmd = './defects4j export -p dir.src.classes'
    result = subprocess.run(
        ['bash', '-c', cmd],
        cwd=base_directory,
        stdout=subprocess.PIPE,
        text=True
    )
    return result.stdout.strip().split("\n")

def get_buggy_commit(project_name, project_version):
    cmd = f'./defects4j query -p {project_name} -q revision.id.buggy'
    result = subprocess.run(
        ['bash', '-c', cmd],
        cwd=DEFECTS4J_BIN,
        stdout=subprocess.PIPE,
        text=True
    )
    row = result.stdout.strip().split("\n")
    for id_commit in row:
        parts = id_commit.split(",")
        if len(parts) < 2:
            continue
        version = parts[0]
        buggy_commit = parts[1]
        if int(version) == project_version:
            return buggy_commit

def unify_d4j():
    df = pd.read_csv(os.path.join(config.DATA_DIR, config.D4J_FILE))
    df['Severity'] = df['Severity'].replace(
        config.d4j_severity_groups["low"], "Low")
    df['Severity'] = df['Severity'].replace(
        config.d4j_severity_groups["medium"], "Medium")
    df['Severity'] = df['Severity'].replace(
        config.d4j_severity_groups["high"], "High")
    df['Severity'] = df['Severity'].replace(
        config.d4j_severity_groups["critical"], "Critical")
    df['Severity'] = df['Severity'].replace(
        config.d4j_severity_groups["not_valid"], "")
    return df

def checkout_projects():
    df = pd.read_csv(os.path.join(config.DATA_DIR, config.D4J_FILE))
    for index, row in df.iterrows():
        project = row[config.PROJECT_NAME_CSV_COL]
        version = row[config.PROJECT_VERSION_CSV_COL]
        directory = os.path.join(config.ROOT_DIR, config.D4J_FOLDER, "{}{}b".format(project, int(version)))
        severity = row[config.PROJECT_Severity_CSV_COL]
        if not pd.isna(severity):
            result = checkout_project(project_name=project, version="{}b".format(version), output=directory)
            assert result == 0
