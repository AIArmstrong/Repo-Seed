# /build - B-MAD Build Phase Command

**Purpose**: Execute the Build phase of B-MAD methodology with systematic quality assurance and comprehensive validation.

## Command Overview
The `/build` command orchestrates systematic construction of solutions using proven development patterns, comprehensive validation, and quality gates throughout the implementation process.

## B-MAD Integration
This command implements the **BUILD** phase of the Build-Measure-Analyze-Deploy methodology:
- Systematic construction with quality gates
- Comprehensive validation throughout development
- Evidence-based implementation decisions
- Documentation-driven development

## Usage
```
/build [component/feature] [--validate] [--test] [--document]
```

### Arguments
- `component/feature`: Specific component or feature to build
- `--validate`: Run validation gates during build process
- `--test`: Execute comprehensive testing during build
- `--document`: Generate documentation during build process

## Pre-Build Validation

### Requirements Validation
Before starting any build process:
- [ ] **Requirements Complete**: All requirements clearly defined with acceptance criteria
- [ ] **Stakeholder Approval**: Requirements validated and approved by stakeholders
- [ ] **Traceability Matrix**: Requirements linked to implementation components
- [ ] **Change Management**: Process for handling requirement changes established

### Architecture Validation
- [ ] **Architecture Documented**: Complete system architecture documented
- [ ] **Technology Rationale**: Technology choices justified with clear rationale
- [ ] **Scalability Plan**: Scalability considerations addressed
- [ ] **Security Design**: Security integrated into architecture design
- [ ] **Peer Review**: Architecture reviewed by qualified team members

## Build Process

### 1. Setup and Initialization
```bash
# Validate environment and dependencies
# Set up development environment
# Initialize project structure
# Configure build tools and automation
```

### 2. Implementation Standards
- **Coding Standards**: Follow established coding practices and patterns
- **Modular Development**: Clear separation of concerns and responsibilities
- **Documentation Standards**: Comprehensive documentation throughout development
- **Version Control**: Systematic version management and change tracking

### 3. Quality Assurance Integration
- **Unit Testing**: Develop comprehensive unit tests (minimum 80% coverage)
- **Code Review**: Implement peer review for all code changes
- **Static Analysis**: Use automated code quality and security analysis
- **Integration Testing**: Test component interactions systematically

### 4. Continuous Validation
Throughout the build process:
- [ ] **Code Quality Check**: Code meets established quality standards
- [ ] **Test Coverage Validation**: Minimum test coverage requirements met
- [ ] **Security Review**: Security considerations addressed
- [ ] **Documentation Complete**: Implementation fully documented

## Quality Gates

### Build Phase Quality Gates
All gates must pass before build completion:

1. **Requirements Validation Gate**
   - All requirements clearly defined and validated
   - Stakeholder approval documented
   - Requirements traceability established

2. **Architecture Review Gate**
   - System architecture documented and approved
   - Technology choices justified
   - Scalability and security addressed

3. **Code Quality Gate**
   - Code meets established standards
   - Peer review completed
   - Static analysis passed
   - Complexity within limits

4. **Test Coverage Gate**
   - Minimum 80% unit test coverage
   - Integration tests for critical paths
   - Test automation integrated
   - Test quality validated

5. **Security Review Gate**
   - Security requirements implemented
   - Vulnerability scanning completed
   - Secure coding practices followed
   - Dependencies security-checked

6. **Documentation Gate**
   - Technical implementation documented
   - User-facing features documented
   - API documentation complete
   - Troubleshooting guide available

## Testing Integration

### Unit Testing Requirements
```python
# Example unit test structure
class TestComponent:
    def test_expected_behavior(self):
        """Test expected use case."""
        assert component.method() == expected_result
    
    def test_edge_case(self):
        """Test edge case handling."""
        assert component.method_with_edge_case() handles correctly
    
    def test_error_handling(self):
        """Test error conditions."""
        with pytest.raises(ExpectedException):
            component.method_with_invalid_input()
```

### Integration Testing Requirements
- Test critical integration paths
- Validate component interactions
- Test external service integrations
- Validate data flow between components

## Documentation Standards

### Required Documentation
1. **Technical Documentation**
   - Implementation details and architecture
   - API documentation with examples
   - Database schema and data models
   - Configuration and deployment guides

2. **User Documentation**
   - User guides and tutorials
   - Feature documentation
   - Troubleshooting guides
   - FAQ and common issues

3. **Developer Documentation**
   - Development setup instructions
   - Contributing guidelines
   - Code standards and patterns
   - Testing procedures

## Error Handling and Recovery

### Systematic Error Management
```python
# Example error handling pattern
try:
    result = perform_operation()
    log_success(operation, result)
    return result
except SpecificException as e:
    log_error(operation, e)
    handle_specific_error(e)
    raise
except Exception as e:
    log_critical_error(operation, e)
    perform_cleanup()
    raise SystemError(f"Critical error in {operation}: {e}")
```

### Recovery Procedures
- Automatic rollback for failed builds
- Clean environment restoration
- Dependency conflict resolution
- Build artifact cleanup

## Performance Considerations

### Build Optimization
- Parallel execution where possible
- Incremental builds for efficiency
- Caching of build artifacts
- Resource usage monitoring

### Quality vs. Speed Balance
- Fast feedback loops for developers
- Comprehensive validation without blocking
- Staged validation for complex builds
- Performance monitoring throughout build

## Command Execution Pattern

### Standard Build Flow
1. **Pre-Build Validation**: Validate requirements and architecture
2. **Environment Setup**: Prepare build environment and dependencies
3. **Implementation**: Execute build with quality gates
4. **Testing Integration**: Run tests and validate coverage
5. **Documentation Generation**: Update and validate documentation
6. **Quality Validation**: Ensure all quality gates passed
7. **Artifact Creation**: Generate build artifacts and deployment packages

### Build Completion Criteria
- [ ] All quality gates passed
- [ ] Test coverage requirements met
- [ ] Documentation complete and accurate
- [ ] Security validation passed
- [ ] Performance requirements met
- [ ] Build artifacts generated successfully

## Integration with Other Commands

### Command Chain Integration
- **Preparation**: Requirements gathering and architecture design
- **Build**: This command (systematic implementation)
- **Measure**: `/measure` command for metrics collection
- **Analyze**: `/analyze` command for data analysis
- **Deploy**: `/deploy` command for production deployment

### Handoff Procedures
- Clear documentation of build outputs
- Validation results and quality metrics
- Known issues and limitations
- Recommendations for next phase

## Customization for Project Types

### Web Applications
- Browser compatibility testing
- Performance optimization
- Accessibility compliance
- SEO optimization

### Mobile Applications
- Device compatibility testing
- Performance profiling
- App store compliance
- Battery usage optimization

### Data Pipelines
- Data validation testing
- Performance benchmarking
- Privacy compliance
- Processing optimization

### Enterprise Systems
- Integration testing
- Security compliance
- Audit trail validation
- Disaster recovery testing

## Success Metrics

### Build Quality Metrics
- Quality gate pass rate: >95%
- Test coverage: >80%
- Code review completion: 100%
- Security scan pass rate: 100%
- Documentation completeness: >90%

### Build Efficiency Metrics
- Build time optimization
- Developer productivity
- Issue resolution time
- First-time success rate

## Example Usage

```bash
# Build a web application component
/build user-authentication --validate --test --document

# Build with specific quality focus
/build payment-processing --security-focus --performance-test

# Build with comprehensive validation
/build complete-system --full-validation --integration-test
```

## Troubleshooting

### Common Issues
1. **Dependency Conflicts**: Use dependency resolution tools and version pinning
2. **Test Failures**: Analyze failures, fix issues, and re-run validation
3. **Quality Gate Failures**: Address specific gate criteria and re-validate
4. **Performance Issues**: Profile and optimize critical paths
5. **Documentation Gaps**: Complete missing documentation and validation

### Recovery Procedures
- Rollback to last known good state
- Incremental problem resolution
- Parallel investigation of multiple issues
- Escalation procedures for critical problems

---

**Build Command - Systematic Construction with Quality Excellence**

*Build systematically, validate continuously, deliver with confidence.*