# Git
Git is a powerful version control system widely used for tracking changes in source code during software development. Created by Linus Torvalds in 2005, Git has become an essential tool for developers worldwide. Understanding Git can significantly enhance your coding efficiency and collaboration.

## Configuration and Setup
## Starting a Project
## Changes and Staging
## Managing Commits
## Branches and Merging
## Sharing and Updating Projects
## Inspection and Comparison
## Working with Specific Commits
## Undoing Changes


----------------------------------------------------------------------------------------------------

## Initialize a new Git repository in the current directory.
```git
git init
```

## Add all to git
```git
git add .
```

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
