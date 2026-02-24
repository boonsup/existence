# Version Control System: Genesis of Existence - Computer Science Edition

## Version Scheme
We use semantic versioning with an additional edition identifier:

```
v<edition>.<major>.<minor>.<patch>
```

Where:
- **edition**: Computer Science Edition identifier (CS1, CS2, etc.)
- **major**: Breaking changes to the framework structure
- **minor**: New features or significant content additions
- **patch**: Bug fixes, corrections, minor improvements

## Current Version
```
vCS1.0.0.0
```

## Version History

### vCS1.0.0.0 (2026-02-24)
- Initial Computer Science Edition
- Based on philosophical framework v1.0
- Includes all 10 chapters adapted for CS pedagogy
- Basic implementation examples for each level
- Initial documentation structure

## Branch Structure

### Main Branches
- **main**: Stable releases
- **develop**: Integration branch for features
- **reframe-plan**: Strategic planning branch

### Feature Branches
- `feature/<name>`: New features or content
- `docs/<name>`: Documentation updates
- `impl/<level>`: Implementation examples for specific levels
- `fix/<issue>`: Bug fixes and corrections

### Release Branches
- `release/vCS1.x.x`: Preparation for specific releases
- `hotfix/vCS1.x.x`: Emergency fixes for released versions

## Commit Message Convention

We follow the Conventional Commits specification:

```
<type>(<scope>): <description>

[optional body]

[optional footer]
```

### Types
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

### Scopes
- `ch0` - `ch9`: Chapter-specific changes
- `core`: Core framework changes
- `impl`: Implementation examples
- `docs`: Documentation
- `ci`: Continuous integration
- `build`: Build system

### Examples
```
feat(ch1): Add binary logic implementation examples
fix(ch3): Correct concurrency example race condition
docs(core): Update framework overview documentation
```

## Release Process

1. **Development**: Work happens on feature branches
2. **Integration**: Merge to `develop` after review
3. **Testing**: Validate on `develop` branch
4. **Release Preparation**: Create `release/vCS1.x.x` branch
5. **Final Testing**: Test release candidate
6. **Merge to Main**: Merge release branch to `main`
7. **Tagging**: Create version tag `vCS1.x.x`
8. **Deployment**: Update documentation and distribution

## Version File Location

Each version has its own directory in `cs_edition/versions/`:
```
versions/
├── vCS1.0.0.0/
│   ├── docs/
│   ├── src/
│   └── CHANGELOG.md
├── vCS1.1.0.0/
│   ├── docs/
│   ├── src/
│   └── CHANGELOG.md
└── current -> vCS1.0.0.0/ (symlink to current version)
```

## Changelog Management

Each version includes a `CHANGELOG.md` with:
- Release date
- Summary of changes
- Breaking changes
- New features
- Bug fixes
- Contributors

## Backup and Archive

- Weekly backups of version directories
- Monthly archives to external storage
- Git repository serves as primary version control
- Version directories provide snapshot-based access

## Migration Between Versions

When breaking changes occur:
1. Document migration guide in `MIGRATION.md`
2. Provide compatibility layers where possible
3. Maintain legacy version support for 6 months
4. Automated migration scripts for implementations

## Quality Gates

Before version release:
- [ ] All tests pass
- [ ] Documentation complete
- [ ] Implementation examples work
- [ ] No known critical issues
- [ ] Performance benchmarks met
- [ ] Security review completed

## Version Control Tools

- **Primary**: Git
- **Backup**: Version directories
- **Documentation**: Markdown files
- **Automation**: CI/CD pipelines
- **Monitoring**: Version health checks

---

*Version Control System Established: 2026-02-24*
*Maintainer: Genesis of Existence CS Edition Team*
*Status: Active*