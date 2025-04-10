# Git Documentation
Git is a powerful version control system widely used for tracking changes in source code during software development. Created by Linus Torvalds in 2005, Git has become an essential tool for developers worldwide. Understanding Git can significantly enhance your coding efficiency and collaboration.

## Table of Contents
1. [Configuration and Setup](#configuration-and-setup)
2. [Starting a Project]()
3. [Changes and Staging]()
4. [Managing Commits]()
5. [Branches and Merging]()
6. [Sharing and Updating Projects]()
7. [Inspection and Comparison]()
8. [Working with Specific Commits]()
9. [Undoing Changes]()

## Configuration and Setup
### Initialize a New Repository
```git
git init
```
Initializes a new Git repository in the current directory.

### Change Remote URL
```git
git remote set-url origin [remote-url]
```
Updates the URL of the remote repository.

### Check Remote URL
```git
git remote -v
```
Displays the current remote repository URLs.

## Starting a Project
### Add Files to Git
```git
git add .
```
Adds all changes in the current directory to the staging area.

## Commit
```git
git commit -m '[message]'
```
```git
git commit --amend
```
## Git remote add
```git
git remote add origin [remote-url]
```

## Clone a specific branch
```git
git clone -b <branchname> <remote-repo-url>
```

## To check status
```git
git status
```
The `git status` command displays the current state of your working directory and staging area. It shows you which files have been modified, which ones are staged for commit, and which ones are not tracked by Git.


## To see branches
```git
git branch
```
The `git branch` command lists all the branches in your Git repository. It helps you visualize the branches you have and see which branch you are currently on (highlighted with an asterisk '*').

## To move one branch to another branch
```git
git checkout [branch-name]
```
The `git checkout` command allows you to switch between branches. Replace `[branch-name]` with the name of the branch you want to switch to. This command is used for navigating between different branches in your repository.

## Merge branch
```git
git merge [branch-name]
```
The `git merge` command combines changes from one branch into another. Replace `[branch-name]` with the name of the branch you want to merge into your current branch. Merging is a way to integrate changes made in one branch into another branch, typically used to bring feature branches into the main development branch.

## Create new branch
```bash
git branch [new-branch-name]
```
## Change remote url
```bash
git remote set-url origin git@github.com:Tiger-Park-Limited/pm-fellowship.git
```

## Check remote url
```bash
git remote -v
```
## Cherry Pick
```bash
git cherry-pick <commit-hash>
```
## Revert
```bash
git revert <commit-hash>
```
------------------------------------------------------------------------
- `init`
- `add`
- `checkout`
- `cherry`
- `config`

## Change editor for git
```
git config --global core.editor "nano"
```
