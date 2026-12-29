# Deploy the writing tool

The project owner runs the terminal commands from the project root and reviews each result before moving to the next stage.

## Name and provenance

The public repository is [stewmckendry/prose-practice](https://github.com/stewmckendry/prose-practice). The command and Python module use the name `writing`. The [README](../README.md) credits Answer.AI and links to Slopometer.

This project imports a published package. [Package metadata](../pyproject.toml) declares the minimum supported version. Record the installed version and this project’s Git commit with each release. An upstream commit hash would be useful if we installed Slopometer from a specific Git revision or copied source from it.

```sh
git rev-parse HEAD
.venv/bin/python -c 'from importlib.metadata import version; print(version("slopometer"))'
```

## 1. Keep the first download notice out of the draft

Slopometer 0.0.15 and 0.0.16 print the spaCy download notice to standard output. While computing the draft, `writing apply` directs those messages to standard error. It writes the finished draft to standard output after scoring succeeds.

Run the output test first with a temporary cache. This needs a network connection and downloads about 40 MB. The temporary directory keeps the usual cache intact.

```sh
source .venv/bin/activate
cache=$(mktemp -d)
XDG_CACHE_HOME="$cache" python -m unittest -v test_writing.TestWriting.test_output_streams
printf 'We leverage data.' | XDG_CACHE_HOME="$cache" writing apply
python -m unittest -v
```

The first test compares standard output with exactly `We use data.` The next command exercises the populated cache. The terminal shows both the draft and the edit report. A failed download or test stops the release here. Review the error before retrying. A populated cache alone cannot demonstrate the fix.

## 2. Verify the public repository

The first push published `main` with GitHub no-reply addresses for both authors and committers. Check the destination and review the commits that will become public before pushing a feature branch.

```sh
gh repo view --json nameWithOwner,visibility,defaultBranchRef
git status -sb
git remote -v
git log --format='%h %ae %ce %s' origin/main..HEAD
git diff --stat origin/main...HEAD
```

## 3. Run continuous integration on GitHub Actions

The [Tests workflow](../.github/workflows/test.yml) runs when someone opens, reopens or updates a pull request targeting `main`. It also runs on pushes to `main`, including merges. Pushing a feature branch alone does not start the job.

The job has read access to repository contents. GitHub checks out the candidate on a fresh Ubuntu runner, sets up Python 3.12 and runs these commands in order.

```sh
python -m pip install .
python -m unittest -v test_writing.TestWriting.test_output_streams
python -m unittest -v
```

The first test exercises the download before any other test can populate the cache. GitHub needs network access to the spaCy model release. The job needs no model service credentials.

After reviewing the workflow commit on its branch, publish the branch and open a pull request.

```sh
git push -u origin HEAD
gh pr create --base main --head "$(git branch --show-current)" --fill
gh pr checks --watch
```

Inspect failures with `gh run list` and `gh run view RUN_ID --log-failed`. The owner decides whether to merge. After merging, check the run on `main` with `gh run list --branch main`. A required merge check is a separate branch protection decision. If the workflow breaks, correct or revert the workflow change through a reviewed commit.

References: [Python workflows](https://docs.github.com/en/actions/tutorials/build-and-test-code/python) and [protected branches](https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches).

## 4. Expose the Python functions to Codex through clikernel

After approval of the skill content, document the existing `check`, `apply` and `rules` functions and register the `writing` module in the `pyskills` entry-point group. The first paragraph of the module docstring becomes the discovery description. Keep `main` as the console entry point. The existing clikernel server can load the skill.

Review the proposed changes to the shared environment before installing.

```sh
kernel_python="$HOME/.venvs/codex-answerai/bin/python"
uv pip check --python "$kernel_python"
uv pip install --python "$kernel_python" --dry-run .
```

The initial preview included a shared `fastcore` upgrade from 2.3.19 to 2.3.47. Recheck the actual versions at deployment time. Save the existing package inventory and original install sources. Rehearse installation and restoration in an isolated environment with the same Python version and dependencies. Confirm existing skills still load. If restoration cannot be verified, leave the shared environment unchanged.

After approval, install the reviewed revision. A regular install keeps later working-tree edits out of other Codex sessions.

```sh
uv pip install --python "$kernel_python" .
uv pip check --python "$kernel_python"
```

In a fresh clikernel Python session, verify discovery, documentation and calls.

```python
list_pyskills()
import writing
doc(writing)
writing.rules('banned')
writing.check('We leverage data.')
writing.apply('We leverage data.')
```

Expect a catalogue entry, the banned vocabulary, a finding for “leverage” and a draft reading “We use data.” Repeat from outside the checkout to exclude an accidental import of the local source. If existing skills fail, restore the previously verified environment and repeat discovery.

Reference: [Answer.AI pyskills](https://github.com/AnswerDotAI/pyskills).
