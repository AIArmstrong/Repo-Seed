# /deploy - B-MAD Deploy Phase Command

**Purpose**: Execute the Deploy phase of B-MAD methodology with systematic deployment, comprehensive validation, and reliable rollback capabilities.

## Command Overview
The `/deploy` command orchestrates systematic deployment of solutions with comprehensive validation, monitoring integration, and proven rollback procedures to ensure reliable production deployment.

## B-MAD Integration
This command implements the **DEPLOY** phase of the Build-Measure-Analyze-Deploy methodology:
- Systematic deployment with comprehensive validation
- Real-time monitoring during deployment process
- Business validation and user acceptance verification
- Reliable rollback capabilities with tested procedures

## Usage
```
/deploy [component/system] [--environment prod|staging|dev] [--validate] [--monitor] [--rollback-plan]
```

### Arguments
- `component/system`: Specific component or entire system to deploy
- `--environment`: Target deployment environment (production, staging, development)
- `--validate`: Run comprehensive validation during deployment
- `--monitor`: Enable enhanced monitoring during deployment
- `--rollback-plan`: Validate and prepare rollback procedures

## Pre-Deployment Validation

### Environment Readiness
Before starting deployment process:
- [ ] **Target Environment Ready**: Environment properly configured and accessible
- [ ] **Dependency Validation**: All dependencies available and compatible
- [ ] **Configuration Validated**: Environment-specific configurations tested
- [ ] **Capacity Planning**: Environment capacity adequate for expected load

### Deployment Readiness
- [ ] **Build Artifacts Ready**: Deployment artifacts built and validated
- [ ] **Database Migrations**: Database schema changes tested and ready
- [ ] **Configuration Changes**: Configuration updates prepared and validated
- [ ] **Rollback Plan Tested**: Rollback procedures validated in staging environment

## Deployment Framework

### 1. Deployment Strategy

#### Blue-Green Deployment
```python
class BlueGreenDeploymentManager:
    """Blue-Green deployment strategy implementation."""
    
    def __init__(self, config):
        self.config = config
        self.load_balancer = LoadBalancerManager(config)
        self.health_checker = HealthChecker(config)
    
    def deploy(self, deployment_artifact, target_environment):
        """Execute blue-green deployment with validation."""
        deployment_result = {
            'strategy': 'blue_green',
            'start_time': datetime.utcnow().isoformat(),
            'environment': target_environment,
            'phases': []
        }
        
        try:
            # Phase 1: Deploy to inactive environment (Green)
            green_phase = self._deploy_to_green_environment(deployment_artifact)
            deployment_result['phases'].append(green_phase)
            
            # Phase 2: Validate green environment
            validation_phase = self._validate_green_environment()
            deployment_result['phases'].append(validation_phase)
            
            # Phase 3: Switch traffic to green environment
            switch_phase = self._switch_traffic_to_green()
            deployment_result['phases'].append(switch_phase)
            
            # Phase 4: Monitor and validate post-switch
            monitoring_phase = self._monitor_post_switch()
            deployment_result['phases'].append(monitoring_phase)
            
            # Phase 5: Decommission blue environment
            cleanup_phase = self._cleanup_blue_environment()
            deployment_result['phases'].append(cleanup_phase)
            
            deployment_result['status'] = 'success'
            deployment_result['end_time'] = datetime.utcnow().isoformat()
            
            return deployment_result
            
        except DeploymentException as e:
            # Execute rollback
            rollback_result = self._execute_rollback(deployment_result)
            deployment_result['rollback'] = rollback_result
            deployment_result['status'] = 'failed'
            deployment_result['error'] = str(e)
            
            raise
    
    def _deploy_to_green_environment(self, artifact):
        """Deploy to inactive (green) environment."""
        return {
            'phase': 'green_deployment',
            'start_time': datetime.utcnow().isoformat(),
            'actions': [
                'Download deployment artifact',
                'Deploy to green servers',
                'Update green environment configuration',
                'Start green environment services'
            ],
            'validation': self._validate_green_deployment(),
            'status': 'completed'
        }
```

#### Rolling Deployment
- Gradual replacement of instances
- Health monitoring during rollout
- Automatic rollback on failure detection
- Zero-downtime deployment capability

#### Canary Deployment
- Small percentage traffic routing to new version
- Performance and error rate monitoring
- Gradual traffic increase based on success metrics
- Automatic rollback on anomaly detection

### 2. Deployment Execution

#### Pre-Deployment Checks
```python
class DeploymentValidator:
    """Comprehensive deployment validation framework."""
    
    def validate_deployment_readiness(self, deployment_config):
        """Validate all deployment prerequisites."""
        validation_results = {
            'overall_status': 'pending',
            'checks': []
        }
        
        # Environment validation
        env_check = self._validate_environment(deployment_config.environment)
        validation_results['checks'].append(env_check)
        
        # Dependency validation
        dep_check = self._validate_dependencies(deployment_config.dependencies)
        validation_results['checks'].append(dep_check)
        
        # Configuration validation
        config_check = self._validate_configuration(deployment_config.configs)
        validation_results['checks'].append(config_check)
        
        # Rollback validation
        rollback_check = self._validate_rollback_plan(deployment_config.rollback_plan)
        validation_results['checks'].append(rollback_check)
        
        # Determine overall status
        failed_checks = [c for c in validation_results['checks'] if c['status'] == 'failed']
        if failed_checks:
            validation_results['overall_status'] = 'failed'
            validation_results['blocking_issues'] = failed_checks
        else:
            validation_results['overall_status'] = 'passed'
        
        return validation_results
    
    def _validate_environment(self, environment_config):
        """Validate target environment readiness."""
        check_result = {
            'check_name': 'environment_validation',
            'status': 'pending',
            'details': []
        }
        
        # Check environment accessibility
        if not self._check_environment_connectivity(environment_config):
            check_result['details'].append('Environment not accessible')
            check_result['status'] = 'failed'
            return check_result
        
        # Check environment capacity
        if not self._check_environment_capacity(environment_config):
            check_result['details'].append('Insufficient environment capacity')
            check_result['status'] = 'failed'
            return check_result
        
        # Check environment health
        if not self._check_environment_health(environment_config):
            check_result['details'].append('Environment health issues detected')
            check_result['status'] = 'failed'
            return check_result
        
        check_result['status'] = 'passed'
        check_result['details'].append('Environment validation successful')
        return check_result
```

#### Deployment Process Orchestration
- Sequential execution of deployment steps
- Real-time status monitoring and logging
- Error detection and immediate response
- Progress reporting to stakeholders

### 3. Monitoring and Validation

#### Real-Time Deployment Monitoring
```python
class DeploymentMonitor:
    """Real-time deployment monitoring and alerting."""
    
    def __init__(self, monitoring_config):
        self.metrics_collector = MetricsCollector(monitoring_config)
        self.alert_manager = AlertManager(monitoring_config)
        self.health_checker = HealthChecker(monitoring_config)
    
    def monitor_deployment(self, deployment_id, monitoring_duration_minutes=30):
        """Monitor deployment with comprehensive metrics collection."""
        monitoring_session = {
            'deployment_id': deployment_id,
            'start_time': datetime.utcnow(),
            'duration_minutes': monitoring_duration_minutes,
            'metrics': [],
            'alerts': [],
            'health_status': []
        }
        
        # Continuous monitoring loop
        end_time = datetime.utcnow() + timedelta(minutes=monitoring_duration_minutes)
        
        while datetime.utcnow() < end_time:
            # Collect current metrics
            current_metrics = self.metrics_collector.collect_all_metrics()
            monitoring_session['metrics'].append({
                'timestamp': datetime.utcnow().isoformat(),
                'metrics': current_metrics
            })
            
            # Check for anomalies and alerts
            alerts = self._check_for_deployment_anomalies(current_metrics)
            if alerts:
                monitoring_session['alerts'].extend(alerts)
                
                # Critical alerts trigger immediate response
                critical_alerts = [a for a in alerts if a['severity'] == 'critical']
                if critical_alerts:
                    return self._handle_critical_deployment_issue(
                        deployment_id, critical_alerts, monitoring_session
                    )
            
            # Health status check
            health_status = self.health_checker.check_system_health()
            monitoring_session['health_status'].append({
                'timestamp': datetime.utcnow().isoformat(),
                'status': health_status
            })
            
            # Wait before next check
            time.sleep(30)  # Check every 30 seconds
        
        # Final validation
        final_validation = self._perform_final_deployment_validation(monitoring_session)
        monitoring_session['final_validation'] = final_validation
        
        return monitoring_session
```

#### Performance Validation
- Response time validation against requirements
- Throughput capacity verification
- Resource utilization monitoring
- Error rate tracking and alerting

#### Business Validation
- User acceptance testing in production
- Business metric validation
- Feature functionality verification
- User experience validation

### 4. Rollback Procedures

#### Automated Rollback Framework
```python
class RollbackManager:
    """Comprehensive rollback management system."""
    
    def __init__(self, rollback_config):
        self.config = rollback_config
        self.deployment_manager = DeploymentManager(rollback_config)
        self.data_manager = DataManager(rollback_config)
    
    def execute_rollback(self, deployment_id, rollback_reason):
        """Execute comprehensive system rollback."""
        rollback_session = {
            'deployment_id': deployment_id,
            'rollback_reason': rollback_reason,
            'start_time': datetime.utcnow().isoformat(),
            'steps': []
        }
        
        try:
            # Step 1: Immediate traffic redirection
            traffic_step = self._redirect_traffic_to_previous_version()
            rollback_session['steps'].append(traffic_step)
            
            # Step 2: Data rollback (if required)
            if self.config.get('data_rollback_required', False):
                data_step = self._rollback_data_changes()
                rollback_session['steps'].append(data_step)
            
            # Step 3: Configuration rollback
            config_step = self._rollback_configuration_changes()
            rollback_session['steps'].append(config_step)
            
            # Step 4: Service restart and validation
            restart_step = self._restart_and_validate_services()
            rollback_session['steps'].append(restart_step)
            
            # Step 5: Post-rollback monitoring
            monitoring_step = self._monitor_post_rollback_system()
            rollback_session['steps'].append(monitoring_step)
            
            rollback_session['status'] = 'success'
            rollback_session['end_time'] = datetime.utcnow().isoformat()
            
            return rollback_session
            
        except Exception as e:
            rollback_session['status'] = 'failed'
            rollback_session['error'] = str(e)
            rollback_session['end_time'] = datetime.utcnow().isoformat()
            
            # Emergency procedures
            self._execute_emergency_procedures(rollback_session)
            raise
    
    def _validate_rollback_capability(self):
        """Validate rollback procedures before deployment."""
        validation_result = {
            'rollback_ready': True,
            'validation_checks': []
        }
        
        # Check previous version availability
        prev_version_check = self._check_previous_version_availability()
        validation_result['validation_checks'].append(prev_version_check)
        
        # Check rollback procedure testing
        procedure_test_check = self._validate_rollback_procedures()
        validation_result['validation_checks'].append(procedure_test_check)
        
        # Check data rollback capability
        data_rollback_check = self._validate_data_rollback_capability()
        validation_result['validation_checks'].append(data_rollback_check)
        
        # Determine overall readiness
        failed_checks = [c for c in validation_result['validation_checks'] if not c['passed']]
        if failed_checks:
            validation_result['rollback_ready'] = False
            validation_result['blocking_issues'] = failed_checks
        
        return validation_result
```

## Quality Gates

### Deploy Phase Quality Gates
All gates must pass before deployment completion:

1. **Environment Validation**
   - Target environment properly configured
   - Dependencies available and compatible
   - Network connectivity validated
   - Capacity adequate for expected load

2. **Rollback Procedures Tested**
   - Rollback plan documented and validated
   - Rollback procedures tested in staging
   - Previous version artifacts available
   - Data rollback procedures validated

3. **Deployment Success Validated**
   - All deployment steps completed successfully
   - System health checks passed
   - Integration points validated
   - Service connectivity verified

4. **Performance Requirements Met**
   - Response times within acceptable limits
   - Throughput capacity meets requirements
   - Resource utilization optimal
   - Error rates within acceptable thresholds

5. **Security Validation Passed**
   - Security configurations validated
   - Access controls functioning correctly
   - Data encryption operational
   - Vulnerability scans completed

6. **User Acceptance Achieved**
   - User acceptance testing completed
   - Business functionality validated
   - User training completed (if required)
   - Support processes operational

## Deployment Best Practices

### Progressive Deployment
```python
def progressive_deployment(deployment_config):
    """Progressive deployment with gradual traffic increase."""
    deployment_stages = [
        {'traffic_percentage': 5, 'monitoring_duration': 30},   # 5% for 30 minutes
        {'traffic_percentage': 25, 'monitoring_duration': 60},  # 25% for 1 hour
        {'traffic_percentage': 50, 'monitoring_duration': 120}, # 50% for 2 hours
        {'traffic_percentage': 100, 'monitoring_duration': 240} # 100% for 4 hours
    ]
    
    for stage in deployment_stages:
        # Route specified percentage of traffic to new version
        route_traffic(stage['traffic_percentage'])
        
        # Monitor for specified duration
        monitoring_result = monitor_deployment(stage['monitoring_duration'])
        
        # Check for issues
        if monitoring_result['has_critical_issues']:
            execute_rollback("Critical issues detected in progressive deployment")
            raise DeploymentException("Progressive deployment failed")
        
        # Continue to next stage if successful
        log_deployment_stage_success(stage)
    
    return "Progressive deployment completed successfully"
```

### Deployment Automation
- Infrastructure as Code (IaC) for environment management
- Automated testing integration
- Configuration management automation
- Monitoring and alerting automation

## Integration with Other B-MAD Phases

### From Analyze Phase
- Receive prioritized recommendations for implementation
- Access risk assessments and mitigation strategies
- Utilize confidence scores for deployment decisions
- Reference success criteria definitions

### To Build Phase (Next Cycle)
- Provide deployment lessons learned
- Share performance data and user feedback
- Document production issues for next iteration
- Supply improvement recommendations

## Customization for Project Types

### Web Applications
- CDN cache invalidation
- Browser cache management
- SEO considerations during deployment
- User session handling

### Mobile Applications
- App store deployment procedures
- Phased rollout capabilities
- Crash reporting and monitoring
- User feedback collection

### Data Pipelines
- Data processing continuity
- Data integrity validation
- Pipeline performance monitoring
- Data quality assurance

### Enterprise Systems
- Business continuity assurance
- Integration point validation
- Compliance requirement verification
- Audit trail maintenance

## Success Metrics

### Deployment Quality Indicators
- Deployment success rate: >99%
- Rollback rate: <5%
- Zero-downtime achievement: >95%
- User impact minimization: Measured
- Security incident rate: 0%

### Deployment Efficiency Metrics
- Deployment time optimization
- Manual effort reduction
- Automated validation coverage
- Mean time to recovery (MTTR)

## Example Usage

```bash
# Production deployment with full validation
/deploy user-authentication --environment prod --validate --monitor

# Staging deployment for testing
/deploy new-features --environment staging --rollback-plan

# Emergency rollback
/deploy --rollback deployment-12345 --reason "critical-performance-issue"

# Canary deployment
/deploy payment-system --strategy canary --percentage 5 --duration 60
```

## Troubleshooting

### Common Deployment Issues
1. **Environment Configuration**: Validate configuration differences between environments
2. **Dependency Conflicts**: Resolve version conflicts and compatibility issues
3. **Performance Degradation**: Monitor and optimize resource utilization
4. **User Impact**: Minimize user disruption through careful timing and communication
5. **Rollback Failures**: Maintain and test rollback procedures regularly

### Emergency Procedures
- Immediate rollback for critical issues
- Communication escalation procedures
- Stakeholder notification protocols
- Post-incident analysis and improvement

---

**Deploy Command - Systematic Deployment with Confidence and Reliability**

*Deploy systematically, validate continuously, rollback confidently.*