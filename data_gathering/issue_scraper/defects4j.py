import os
import subprocess
import pandas as pd
import config

DEFECTS4J_BIN = r"D:\defects4j-master\framework\bin"  # Update if needed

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
        version = id_commit.split(",")[0]
        buggy_commit = id_commit.split(",")[1]
        if int(version) == project_version:
            return buggy_commit

def unify_d4j():
    df = pd.read_csv(os.path.join(config.DATA_DIR, config.D4J_FILE))
    df['Severity'].replace(
        config.d4j_severity_groups["low"], "Low", inplace=True)
    df['Severity'].replace(
        config.d4j_severity_groups["medium"], "Medium", inplace=True)
    df['Severity'].replace(
        config.d4j_severity_groups["high"], "High", inplace=True)
    df['Severity'].replace(
        config.d4j_severity_groups["critical"], "Critical", inplace=True)
    df['Severity'].replace(
        config.d4j_severity_groups["not_valid"], "", inplace=True)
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
