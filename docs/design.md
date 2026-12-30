# How prose-practice fits together

The terminal and Python callers share three functions in [writing/core.py](../writing/core.py). [Slopometer](https://github.com/AnswerDotAI/slopometer) supplies the findings. Installing this package in the shared clikernel environment makes the same functions discoverable from other projects. Dashed lines mark proposed connections.

## Application architecture

```mermaid
flowchart TD
    User["Writer"] --> CLI["writing command"] --> Main
    Codex --> MCP["clikernel MCP server"] --> Kernel["Python kernel"]
    Kernel -.-> Skill["writing.skill"]
    subgraph App["prose-practice · writing.core"]
        Main["main()"] --> Check["check(text)"]
        Main --> Apply["apply(text)"]
        Main --> Rules["rules(name=None)"]
    end
    Skill -.-> Check
    Skill -.-> Apply
    Skill -.-> Rules
    subgraph Engine["Answer.AI · slopometer"]
        Score["slopometer.score.score_text()"] --> Result["slopometer.score.Result"]
        Result --> Findings["slopometer.core.Finding objects"]
        Registry["slopometer.core.rules"]
        Lex["slopometer.lexicon dictionaries"]
    end
    Check --> Score
    Apply --> Score
    Check --> Registry
    Rules --> Registry
    Rules --> Lex
    style App fill:#dbeafe,stroke:#2563eb
    style Engine fill:#dcfce7,stroke:#16a34a
```

## How Codex discovers writing

Clikernel is the Model Context Protocol (MCP) server Codex already uses to execute Python. Its Python kernel runs in `~/.venvs/codex-answerai`. A pyskill is an importable Python module that the kernel can discover through [pyskills](https://github.com/AnswerDotAI/pyskills). The module can call ordinary libraries whether or not those libraries offer skills.

### Installation and registration

```mermaid
flowchart TD
    Project["GitHub repository: prose-practice"] --> Config["pyproject.toml"]
    Config --> Script["project.scripts<br/>writing = writing.core:main"]
    Config --> Entry["project.entry-points.pyskills<br/>writing = writing.skill"]
    Script --> Cmd["Terminal command"] --> Main["writing.core.main()"]
    subgraph Shared["~/.venvs/codex-answerai · proposed installation"]
        Meta["writing distribution metadata<br/>entry_points.txt · pyskills group"]
        Mod["writing.skill module<br/>module docstring and public functions"]
        Lib["slopometer package"]
        Discovery["pyskills.list_pyskills()"]
        Discovery -->|reads registered module names| Meta
        Discovery -->|reads first docstring paragraph without importing| Mod
        Mod -->|imports when loaded| Lib
    end
    Entry -.-> Meta
    Project -.->|install package| Mod
    Config -.->|runtime dependency| Lib
```

The two entries in [pyproject.toml](../pyproject.toml) serve different callers. The existing console entry names a callable. The pyskill entry names a module. The name to the left of the equals sign is the registration key. The value on the right tells Python what to load.

| Distribution | Group | Key | Target | What the caller gets |
| --- | --- | --- | --- | --- |
| `fastaistyle` | `pyskills` | `fastaistyle` | `chkstyle.skill` | Existing example in the shared kernel |
| `writing` | `console_scripts` | `writing` | `writing.core:main` | Terminal program |
| `writing` | `pyskills` | `writing` | `writing.skill` | Discoverable Python module |

Slopometer 0.0.15 and 0.0.16 register a console command and a Fastship entry. Neither distribution registers a pyskill. The skill belongs to prose-practice because it exposes our feedback, rule views and edit reports.

[writing/skill.py](../writing/skill.py) supplies the catalogue description and usage guidance. It shares the public functions from [writing/core.py](../writing/core.py) with [writing/__init__.py](../writing/__init__.py). The core module defines `__all__` once, keeping `check`, `apply` and `rules` available through both imports. The console entry point calls `main` directly.

### One request at runtime

```mermaid
sequenceDiagram
    actor User as Writer
    participant C as Codex
    participant M as clikernel MCP server
    participant K as Python kernel
    participant P as pyskills
    participant W as writing
    participant S as slopometer.score
    User->>C: Check "We leverage data."
    C->>M: exec with list_pyskills()
    M->>K: Execute Python
    K->>P: list_pyskills()
    P-->>K: Module names and summaries
    K-->>M: Catalogue
    M-->>C: Catalogue includes writing.skill
    C->>M: exec with import writing.skill and doc(writing.skill)
    M->>K: Import module and render its documentation
    K-->>M: Available functions and contracts
    M-->>C: Documentation
    C->>M: exec with writing.check("We leverage data.")
    M->>K: Execute in the same kernel
    K->>W: check(text)
    W->>S: score_text(text, min_words=0)
    S-->>W: Result with a banned finding
    W-->>K: Formatted feedback
    K-->>M: Python result
    M-->>C: Feedback
    C-->>User: Explain the match and suggestion
```

Discovery happens when Codex requests the catalogue. Codex chooses which module to import and which function to call. The kernel can reuse imports across calls. No shell command, extra MCP server or separate model service is involved in scoring.

| Python call | What Codex receives |
| --- | --- |
| `writing.rules()` | An alphabetical index of checks |
| `writing.rules('banned')` | The rule description, scope, base weight and public vocabulary |
| `writing.check(text)` | Feedback formatted as a string |
| `writing.apply(text)` | A revised string and a list of `(Finding, status)` pairs |

Only `main()` reads standard input and prints the terminal report. Python callers pass a string directly and can inspect each finding. The first model download can still print a library message in the kernel. Applying suggestions leaves files untouched.

### How to tell whether installation worked

At design time, the shared kernel could locate the source module while working in this checkout. Outside the checkout its interpreter could locate neither `writing` nor `slopometer`. The catalogue contained `chkstyle.skill` but no writing entry.

After the proposed installation, start a fresh clikernel session outside the checkout. Check `sys.executable` for the shared interpreter, `list_pyskills()` for discovery, `writing.__file__` after import for the installed source and `doc(writing.skill)` for the public interface. A call to `writing.check('We leverage data.')` should identify “leverage” and suggest “use”. See the [deployment plan](deploy.md) for the dependency review and installation steps.

## Inside Slopometer

```mermaid
flowchart TD
    Text["text: str"] --> Score["slopometer.score.score_text()"]
    subgraph Segment["slopometer.segment"]
        Split["segment()"] --> Blocks["Block objects"]
        Blocks --> Count["scored_words()"]
    end
    Score --> Split
    Blocks --> Parse["slopometer.para.parse_blocks()"]
    subgraph NLP["spaCy"]
        Model["en_core_web_md"] --> Docs["Doc objects with sentences and tokens"]
    end
    Parse --> Model
    Docs --> Run["slopometer.score._run_rules()"]
    Blocks --> Run
    Registry["slopometer.core.rules"] --> Run
    subgraph Detectors["Registered detectors"]
        Lex["slopometer.lexicon"]
        Syn["slopometer.syntax"]
        Para["slopometer.para"]
        Other["slopometer.core and slopometer.score"]
    end
    Run --> Lex
    Run --> Syn
    Run --> Para
    Run --> Other
    Lex --> Findings["Finding objects"]
    Syn --> Findings
    Para --> Findings
    Other --> Findings
    Findings --> Result["Result"]
    Count --> Result
    style NLP fill:#fef3c7,stroke:#d97706
    style Detectors fill:#dcfce7,stroke:#16a34a
```

Importing the scoring module registers the detectors through `@rule`. Slopometer preserves original character positions while it separates Markdown blocks. spaCy parses prose blocks. The rule browser can read the registry without parsing a passage.

## Data structures

```mermaid
classDiagram
    class Result {
        str txt
        list findings
        int words
        int total
        float density
        int worst
        bool too_short
        location(finding)
    }
    class Finding {
        str rule
        int tell
        int start
        int end
        str text
        int weight
        str suggestion
        str advice
    }
    class RuleFunction {
        str __doc__
        int weight
        str level
        int tell
    }
    class WritingCore {
        main()
        check(text)
        apply(text)
        rules(name)
    }
    Result "1" *-- "0..*" Finding
    Finding ..> RuleFunction : names a registered check
    WritingCore ..> Result : reads
    WritingCore ..> Finding : reports and applies
    WritingCore ..> RuleFunction : looks up metadata
```

`WritingCore` represents the `writing.core` module. `RuleFunction` represents a Python function with attributes set by the decorator. Some fields, including `suggestion` and `tell`, can be absent. The wrapper uses the finding’s actual weight for feedback and the registered base weight for rule details.

## Development and continuous integration

```mermaid
flowchart TD
    subgraph Local["Local development"]
        Source["writing package"] --> Git["Local Git repository"]
        Tests["test_writing.py"] --> Git
        Config["pyproject.toml"] --> Git
        Config --> Venv[".venv · Python 3.12"]
    end
    subgraph GitHub["GitHub · stewmckendry/prose-practice"]
        Branch["Feature branch"] --> PR["Pull request targeting main"]
        PR -->|Owner merges| Main["main"]
    end
    subgraph CI["GitHub Actions · Tests"]
        Runner["ubuntu-latest"] --> Checkout["actions/checkout"]
        Checkout --> Python["actions/setup-python"]
        Python --> Install["python -m pip install ."]
        Install --> First["TestWriting.test_output_streams"]
        First --> Suite["python -m unittest -v"]
        Suite --> Status["Check result"]
    end
    Git -->|git push| Branch
    PR -->|pull_request| Runner
    Main -->|push| Runner
    style Local fill:#dbeafe,stroke:#2563eb
    style GitHub fill:#f3e8ff,stroke:#9333ea
    style CI fill:#dcfce7,stroke:#16a34a
```

The [workflow](../.github/workflows/test.yml) checks output separation before other tests can cache the spaCy model. A successful run reports the result to GitHub. Installation into the shared Codex environment is a separate operation.

## Python environments

```mermaid
flowchart TD
    Repo["prose-practice source"]
    subgraph Project["Project · .venv"]
        A["Python 3.12"] --> B["writing"] --> D["slopometer"] --> E["spaCy"]
        A --> F["fastaistyle"]
    end
    subgraph Shared["Shared · ~/.venvs/codex-answerai"]
        G["clikernel"] --> H["Python 3.13 kernel"]
        H --> I["pyskills"]
        I --> J["aai_pyskills.coding_patterns"]
        I --> K["chkstyle.skill"]
        I --> L["exhash.skill"]
        I -.-> W["writing.skill"]
        W -.-> S["slopometer and spaCy"]
    end
    subgraph Runner["GitHub Actions runner"]
        P["Python 3.12"] --> Q["writing"] --> R["slopometer"] --> T["spaCy"]
    end
    Repo -->|editable install| B
    Repo -.->|proposed regular install| W
    Repo -->|workflow installation| Q
    Terminal --> A
    Codex --> G
    style Project fill:#dbeafe,stroke:#2563eb
    style Shared fill:#fef3c7,stroke:#d97706
    style Runner fill:#dcfce7,stroke:#16a34a
```

## Responsibility by component

| Component | Responsibility | Maintainer |
| --- | --- | --- |
| [writing/core.py](../writing/core.py) | Rule views, feedback, edit selection and terminal output | prose-practice |
| [pyproject.toml](../pyproject.toml) | Packaging, dependency declaration and entry points | prose-practice |
| [test_writing.py](../test_writing.py) | Behavioural checks | prose-practice |
| [test.yml](../.github/workflows/test.yml) | Continuous integration workflow | prose-practice |
| `slopometer.score` | Scoring and source locations | Answer.AI |
| `slopometer.core` | Rule registration and findings | Answer.AI |
| `slopometer.segment` | Markdown blocks and positions | Answer.AI |
| `slopometer.lexicon` | Vocabulary checks | Answer.AI |
| `slopometer.syntax` | Grammatical checks | Answer.AI |
| `slopometer.para` | Block parsing and paragraph analysis | Answer.AI |
| `spaCy` | Linguistic analysis | Explosion |
| `pyskills` | Python module discovery and documentation | Answer.AI |
| `clikernel` | Persistent Python execution through MCP | Answer.AI |
| GitHub Actions | Hosted workflow execution | GitHub |
