# /analyze - B-MAD Analyze Phase Command

**Purpose**: Execute the Analyze phase of B-MAD methodology with comprehensive data analysis, pattern identification, and evidence-based recommendation generation.

## Command Overview
The `/analyze` command orchestrates systematic analysis of measurement data to identify trends, problems, opportunities, and generate evidence-based recommendations with mathematical confidence scoring.

## B-MAD Integration
This command implements the **ANALYZE** phase of the Build-Measure-Analyze-Deploy methodology:
- Comprehensive analysis of collected measurement data
- Pattern identification for problems and opportunities
- Root cause analysis for identified issues
- Evidence-based recommendations with confidence scoring

## Usage
```
/analyze [data-source/component] [--confidence 85] [--depth deep] [--focus performance|quality|user|business]
```

### Arguments
- `data-source/component`: Specific data source or component to analyze
- `--confidence`: Minimum confidence threshold for recommendations (70-95%)
- `--depth`: Analysis depth (surface, standard, deep, comprehensive)
- `--focus`: Analysis focus area (performance, quality, user experience, business impact)

## Pre-Analysis Validation

### Data Readiness Assessment
Before starting analysis process:
- [ ] **Data Availability**: Sufficient measurement data available for analysis
- [ ] **Data Quality**: Data completeness and accuracy validated
- [ ] **Baseline Comparison**: Baseline metrics available for comparison
- [ ] **Analysis Tools**: Required analysis tools and frameworks available

### Analysis Scope Definition
- [ ] **Analysis Objectives**: Clear objectives and questions to be answered
- [ ] **Success Criteria**: Definition of successful analysis outcomes
- [ ] **Time Period**: Appropriate time period for analysis selected
- [ ] **Stakeholder Requirements**: Stakeholder information needs identified

## Analysis Framework

### 1. Data Analysis

#### Trend Analysis
```python
import pandas as pd
import numpy as np
from scipy import stats
import matplotlib.pyplot as plt

class TrendAnalyzer:
    """Comprehensive trend analysis for metrics data."""
    
    def analyze_trends(self, data, metric_name, confidence_level=0.95):
        """Analyze trends with statistical significance testing."""
        # Convert to time series
        ts_data = pd.DataFrame(data)
        ts_data['timestamp'] = pd.to_datetime(ts_data['timestamp'])
        ts_data = ts_data.set_index('timestamp')
        
        results = {
            'metric': metric_name,
            'trend_direction': self._detect_trend_direction(ts_data),
            'trend_strength': self._calculate_trend_strength(ts_data),
            'statistical_significance': self._test_significance(ts_data, confidence_level),
            'seasonal_patterns': self._detect_seasonality(ts_data),
            'anomalies': self._detect_anomalies(ts_data),
            'forecast': self._generate_forecast(ts_data),
            'confidence_score': self._calculate_confidence(ts_data)
        }
        
        return results
    
    def _detect_trend_direction(self, data):
        """Detect overall trend direction."""
        # Linear regression to determine trend
        x = np.arange(len(data))
        y = data.values.flatten()
        slope, intercept, r_value, p_value, std_err = stats.linregress(x, y)
        
        if p_value < 0.05:  # Statistically significant
            if slope > 0:
                return "increasing"
            elif slope < 0:
                return "decreasing"
        return "stable"
    
    def _calculate_confidence(self, data):
        """Calculate confidence score for trend analysis."""
        # Base confidence on data quality and statistical significance
        data_quality_score = self._assess_data_quality(data)
        statistical_score = self._assess_statistical_strength(data)
        
        # Combine scores (weighted average)
        confidence = (data_quality_score * 0.6) + (statistical_score * 0.4)
        return max(70, min(95, confidence))  # Ensure 70-95% range
```

#### Comparative Analysis
- Comparison against baseline metrics
- Period-over-period analysis
- Component-to-component comparison
- Industry benchmark comparison

#### Correlation Analysis
```python
def analyze_correlations(metrics_data, threshold=0.7):
    """Identify correlations between different metrics."""
    correlation_matrix = metrics_data.corr()
    
    strong_correlations = []
    for i in range(len(correlation_matrix.columns)):
        for j in range(i+1, len(correlation_matrix.columns)):
            corr_value = correlation_matrix.iloc[i, j]
            if abs(corr_value) > threshold:
                strong_correlations.append({
                    'metric_1': correlation_matrix.columns[i],
                    'metric_2': correlation_matrix.columns[j],
                    'correlation': corr_value,
                    'strength': 'strong' if abs(corr_value) > 0.8 else 'moderate',
                    'direction': 'positive' if corr_value > 0 else 'negative'
                })
    
    return strong_correlations
```

### 2. Problem Identification

#### Performance Issues Detection
```python
class PerformanceProblemDetector:
    """Detect performance problems from measurement data."""
    
    def __init__(self, thresholds):
        self.thresholds = thresholds
    
    def detect_problems(self, performance_data):
        """Comprehensive performance problem detection."""
        problems = []
        
        # Response time issues
        if performance_data['avg_response_time'] > self.thresholds['response_time']:
            problems.append({
                'type': 'performance_degradation',
                'category': 'response_time',
                'severity': self._calculate_severity(
                    performance_data['avg_response_time'], 
                    self.thresholds['response_time']
                ),
                'description': f"Average response time ({performance_data['avg_response_time']}ms) exceeds threshold",
                'impact': 'user_experience',
                'confidence': 90
            })
        
        # Throughput issues
        if performance_data['throughput'] < self.thresholds['min_throughput']:
            problems.append({
                'type': 'capacity_issue',
                'category': 'throughput',
                'severity': self._calculate_severity(
                    self.thresholds['min_throughput'] - performance_data['throughput'],
                    self.thresholds['min_throughput'] * 0.2
                ),
                'description': f"Throughput ({performance_data['throughput']} RPS) below minimum threshold",
                'impact': 'system_capacity',
                'confidence': 85
            })
        
        return problems
    
    def _calculate_severity(self, actual_deviation, threshold_range):
        """Calculate problem severity based on threshold deviation."""
        severity_ratio = actual_deviation / threshold_range
        
        if severity_ratio > 2.0:
            return 'critical'
        elif severity_ratio > 1.5:
            return 'high'
        elif severity_ratio > 1.0:
            return 'medium'
        else:
            return 'low'
```

#### Quality Issues Detection
- Code quality degradation patterns
- Test coverage decline
- Defect rate increases
- User satisfaction drops

#### User Experience Issues Detection
- Usability problem identification
- User journey bottlenecks
- Feature adoption issues
- User retention problems

### 3. Opportunity Identification

#### Optimization Opportunities
```python
class OptimizationOpportunityIdentifier:
    """Identify system and process optimization opportunities."""
    
    def identify_opportunities(self, system_metrics, business_metrics):
        """Comprehensive opportunity identification."""
        opportunities = []
        
        # Performance optimization opportunities
        perf_opportunities = self._identify_performance_opportunities(system_metrics)
        opportunities.extend(perf_opportunities)
        
        # Cost optimization opportunities
        cost_opportunities = self._identify_cost_opportunities(business_metrics)
        opportunities.extend(cost_opportunities)
        
        # User experience opportunities
        ux_opportunities = self._identify_ux_opportunities(system_metrics)
        opportunities.extend(ux_opportunities)
        
        # Business process opportunities
        process_opportunities = self._identify_process_opportunities(business_metrics)
        opportunities.extend(process_opportunities)
        
        # Prioritize opportunities
        return self._prioritize_opportunities(opportunities)
    
    def _prioritize_opportunities(self, opportunities):
        """Prioritize opportunities based on impact and effort."""
        for opportunity in opportunities:
            # Calculate priority score (impact/effort ratio)
            impact_score = opportunity.get('impact_score', 5)
            effort_score = opportunity.get('effort_score', 5)
            
            opportunity['priority_score'] = impact_score / effort_score
            opportunity['priority_level'] = self._get_priority_level(opportunity['priority_score'])
        
        # Sort by priority score (descending)
        return sorted(opportunities, key=lambda x: x['priority_score'], reverse=True)
```

#### Innovation Opportunities
- Technology adoption opportunities
- Process automation possibilities
- New feature opportunities
- Market expansion possibilities

### 4. Root Cause Analysis

#### Systematic Root Cause Investigation
```python
class RootCauseAnalyzer:
    """Systematic root cause analysis framework."""
    
    def analyze_root_causes(self, problem_description, related_metrics):
        """Perform comprehensive root cause analysis."""
        analysis_result = {
            'problem': problem_description,
            'investigation_method': '5_whys_plus_data_analysis',
            'root_causes': [],
            'contributing_factors': [],
            'evidence': [],
            'confidence_score': 0
        }
        
        # Apply 5 Whys methodology with data backing
        why_analysis = self._perform_5_whys(problem_description, related_metrics)
        analysis_result['root_causes'] = why_analysis['root_causes']
        
        # Identify contributing factors
        contributing_factors = self._identify_contributing_factors(related_metrics)
        analysis_result['contributing_factors'] = contributing_factors
        
        # Gather supporting evidence
        evidence = self._gather_evidence(problem_description, related_metrics)
        analysis_result['evidence'] = evidence
        
        # Calculate confidence in root cause identification
        analysis_result['confidence_score'] = self._calculate_confidence(
            why_analysis, contributing_factors, evidence
        )
        
        return analysis_result
    
    def _perform_5_whys(self, problem, metrics_data):
        """Perform 5 Whys analysis with metrics data support."""
        whys = []
        current_problem = problem
        
        for i in range(5):
            why_question = f"Why does {current_problem} occur?"
            
            # Analyze metrics to find data-supported answer
            answer = self._analyze_metrics_for_why(current_problem, metrics_data)
            
            whys.append({
                'level': i + 1,
                'question': why_question,
                'answer': answer['answer'],
                'supporting_data': answer['data'],
                'confidence': answer['confidence']
            })
            
            current_problem = answer['answer']
            
            # Stop if we can't find more specific causes
            if answer['confidence'] < 75:
                break
        
        # Identify root causes from final levels
        root_causes = [why['answer'] for why in whys[-2:] if why['confidence'] > 80]
        
        return {'whys_chain': whys, 'root_causes': root_causes}
```

## Evidence-Based Recommendations

### Recommendation Generation Framework
```python
class RecommendationEngine:
    """Generate evidence-based recommendations with confidence scoring."""
    
    def generate_recommendations(self, analysis_results):
        """Generate comprehensive recommendations from analysis."""
        recommendations = []
        
        # Problem-solving recommendations
        for problem in analysis_results['problems']:
            problem_recommendations = self._generate_problem_recommendations(problem)
            recommendations.extend(problem_recommendations)
        
        # Optimization recommendations
        for opportunity in analysis_results['opportunities']:
            optimization_recommendations = self._generate_optimization_recommendations(opportunity)
            recommendations.extend(optimization_recommendations)
        
        # Strategic recommendations
        strategic_recommendations = self._generate_strategic_recommendations(analysis_results)
        recommendations.extend(strategic_recommendations)
        
        # Score and prioritize all recommendations
        return self._score_and_prioritize(recommendations)
    
    def _score_and_prioritize(self, recommendations):
        """Apply confidence scoring and prioritization."""
        for recommendation in recommendations:
            # Calculate confidence score (70-95% range)
            confidence = self._calculate_recommendation_confidence(recommendation)
            recommendation['confidence_score'] = max(70, min(95, confidence))
            
            # Calculate impact score
            recommendation['impact_score'] = self._assess_impact(recommendation)
            
            # Calculate implementation effort
            recommendation['effort_score'] = self._assess_effort(recommendation)
            
            # Calculate overall priority
            recommendation['priority_score'] = (
                recommendation['impact_score'] / recommendation['effort_score'] *
                (recommendation['confidence_score'] / 100)
            )
        
        # Sort by priority score
        return sorted(recommendations, key=lambda x: x['priority_score'], reverse=True)
```

### Recommendation Categories

#### Immediate Actions (High Priority, High Confidence)
- Critical performance fixes
- Security vulnerability patches
- System stability improvements
- User experience critical issues

#### Short-term Improvements (Medium Priority, High Confidence)
- Performance optimizations
- Quality improvements
- User experience enhancements
- Process automation

#### Strategic Initiatives (Variable Priority, Medium-High Confidence)
- Technology upgrades
- Architecture improvements
- New feature development
- Market expansion opportunities

## Quality Gates

### Analyze Phase Quality Gates
All gates must pass before analysis completion:

1. **Comprehensive Data Analysis**
   - Trend analysis completed for all key metrics
   - Statistical significance validated
   - Comparative analysis against baselines
   - Correlation analysis performed

2. **Root Cause Identification**
   - Root causes identified for all major problems
   - Evidence supporting root cause conclusions
   - Contributing factors documented
   - Confidence scores assigned to all conclusions

3. **Optimization Opportunities Identified**
   - Systematic opportunity identification completed
   - Impact and effort assessments performed
   - Prioritization framework applied
   - Implementation feasibility assessed

4. **Evidence-Based Recommendations**
   - All recommendations backed by data analysis
   - Confidence scores assigned (70-95% range)
   - Alternative approaches considered
   - Risk assessments completed

5. **Decision Documentation**
   - Analysis methodology documented
   - Data sources and limitations noted
   - Assumptions clearly stated
   - Uncertainty and risks acknowledged

## Analysis Deliverables

### Comprehensive Analysis Report
```python
def generate_analysis_report(analysis_results):
    """Generate comprehensive analysis report."""
    report = {
        'executive_summary': {
            'key_findings': analysis_results['key_findings'],
            'critical_issues': analysis_results['critical_issues'],
            'top_opportunities': analysis_results['opportunities'][:5],
            'confidence_summary': calculate_overall_confidence(analysis_results)
        },
        'detailed_analysis': {
            'trend_analysis': analysis_results['trends'],
            'problem_analysis': analysis_results['problems'],
            'opportunity_analysis': analysis_results['opportunities'],
            'root_cause_analysis': analysis_results['root_causes']
        },
        'recommendations': {
            'immediate_actions': filter_by_priority(analysis_results['recommendations'], 'immediate'),
            'short_term_improvements': filter_by_priority(analysis_results['recommendations'], 'short_term'),
            'strategic_initiatives': filter_by_priority(analysis_results['recommendations'], 'strategic')
        },
        'supporting_data': {
            'data_sources': analysis_results['data_sources'],
            'methodology': analysis_results['methodology'],
            'assumptions': analysis_results['assumptions'],
            'limitations': analysis_results['limitations']
        }
    }
    
    return report
```

## Integration with Other B-MAD Phases

### From Measure Phase
- Receive comprehensive measurement data
- Access baseline comparisons
- Utilize trend data and monitoring alerts
- Reference data quality assessments

### To Deploy Phase
- Provide prioritized recommendations
- Supply risk assessments
- Share confidence scores for decisions
- Document success criteria for implementations

## Success Metrics

### Analysis Quality Indicators
- Data analysis completeness: 100%
- Root cause identification accuracy: >85%
- Recommendation confidence scores: 70-95%
- Stakeholder satisfaction with insights: >90%

### Analysis Impact Metrics
- Recommendations implemented: >80%
- Problem resolution rate: >75%
- Optimization impact measurement: Quantified
- Decision-making improvement: Measured

## Example Usage

```bash
# Comprehensive system analysis
/analyze complete-system --depth comprehensive --confidence 85

# Performance-focused analysis
/analyze --focus performance --depth deep

# Quick analysis of specific component
/analyze user-authentication --depth standard --confidence 80

# Business impact analysis
/analyze --focus business --depth deep --confidence 90
```

## Troubleshooting

### Common Analysis Challenges
1. **Insufficient Data**: Extend measurement period or expand data collection
2. **Data Quality Issues**: Implement data validation and cleaning procedures
3. **Complex Correlations**: Use advanced statistical methods and domain expertise
4. **Conflicting Evidence**: Perform deeper investigation and seek additional data sources
5. **Low Confidence Scores**: Gather more evidence and validate assumptions

---

**Analyze Command - Data-Driven Insights for Evidence-Based Decisions**

*Analyze systematically, identify accurately, recommend confidently.*