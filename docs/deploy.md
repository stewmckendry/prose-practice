# Distribution and deployment

[prose-practice](https://github.com/stewmckendry/prose-practice) distributes the `writing` Python package through [GitHub Releases](https://github.com/stewmckendry/prose-practice/releases). Install a tagged version for everyday use or [install a checkout](plan.md) to work on the code. Publishing a release leaves existing installations unchanged.

## Install or update a clikernel environment

Install `writing` in the Python environment that runs your clikernel kernel. Run `import sys` followed by `sys.executable` in the kernel to find the interpreter. In your terminal, set `kernel_python` to that path. The example uses [uv](https://docs.astral.sh/uv/) and release `v0.1.0`.

```sh
kernel_python="$HOME/.venvs/codex-answerai/bin/python"
package="writing @ git+https://github.com/stewmckendry/prose-practice.git@v0.1.0"
uv pip install --python "$kernel_python" --dry-run "$package"
```

Review the proposed dependency changes if other tools share this environment. To install the release, run

```sh
uv pip install --python "$kernel_python" "$package"
uv pip check --python "$kernel_python"
```

For a later release, change the tag in `package` and repeat the commands. The tag fixes the version of `writing`. [Package metadata](../pyproject.toml) sets a minimum version for Slopometer. Different environments can have different checks and suggestions.

Start a fresh clikernel session outside the checkout. Look for `writing.skill` in the [pyskills](https://github.com/AnswerDotAI/pyskills) catalogue.

```python
list_pyskills()
import writing.skill
writing.__file__
doc(writing.skill)
writing.skill.check("We leverage data.")
```

The path identifies the installed copy. The finding for “leverage” suggests “use”. If the import works only inside the checkout, compare `sys.executable` with `kernel_python`. See [how discovery works](design.md#how-codex-discovers-writing).

## Continuous integration

GitHub Actions runs [Tests](../.github/workflows/test.yml) when you open, reopen or push commits to a pull request targeting `main`. Each push to `main`, including a merge, starts another run. Pushing a feature branch without an open pull request starts neither workflow.

The job runs on a fresh Ubuntu runner with Python 3.12. The isolated import checks that the installed package works without the checkout on Python’s search path.

```sh
python -m pip install .
python -I -c "from writing import check, apply, rules"
python -m unittest -v test_writing.TestWriting.test_output_streams
python -m unittest -v
```

The first test runs before the suite can cache the spaCy model. It checks that the download notice and edit report stay out of the draft. The runner needs network access for the download.

Use `gh pr checks --watch` on a pull request branch. Use `gh run list --branch main` after a merge. To inspect a failure, replace `RUN_ID` in `gh run view RUN_ID --log-failed` with the run number from `gh run list`.

## Publishing a release

Pushing a tag matching `v*` starts [Release](../.github/workflows/release.yml). The job reads `project.version` from [pyproject.toml](../pyproject.toml) at the tagged commit. If the tag equals `v` followed by that version, the job runs `gh release create` with generated notes. The release is public. The job does not publish to PyPI, check the branch or wait for Tests.

For example, after merging a version change to `0.1.1`, check the commit and its test result before tagging it.

```sh
git switch main
git pull --ff-only
git log -1 --oneline
gh run list --workflow Tests --commit "$(git rev-parse HEAD)"
```

The first command below creates a local tag. The second starts publication on GitHub.

```sh
git tag -a v0.1.1 -m "Release v0.1.1"
git push origin refs/tags/v0.1.1
```

Check the run with `gh run list --workflow Release`. Once it finishes, read the notes with `gh release view v0.1.1`.

If the version check fails, the tag stays on GitHub without a release. A rerun reads the same commit. For a mistyped tag, push the correct unused tag. For a wrong package version, correct it in a pull request and tag the corrected commit with a new version.
