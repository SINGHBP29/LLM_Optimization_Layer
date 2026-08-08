"""Unit tests for Data & Model Layer, Configuration Store, Data Store, Observability, and MLOps."""

from prompt_compiler.infrastructure.config_store import (
    ConfigStore,
    RolePatternsConfig,
    RulesConfig,
    SystemConfig,
    ThresholdConfig,
)
from prompt_compiler.infrastructure.data_store import (
    AnalyticsDBAdapter,
    LogsDBAdapter,
    RedisCacheAdapter,
    UserFeedbackDBAdapter,
)
from prompt_compiler.infrastructure.model_store import (
    LocalEmbeddingModel,
    RoleClassifierModel,
    SemanticRedundancyModel,
)
from prompt_compiler.mlops import ABTestingRouter, ModelTrainingPipeline, VersioningTracker
from prompt_compiler.observability import PrometheusMetricsCollector, JaegerPipelineTracer


def test_configuration_store() -> None:
    store = ConfigStore()
    sys_cfg = SystemConfig()
    rules_cfg = RulesConfig()
    thresh_cfg = ThresholdConfig()
    patterns_cfg = RolePatternsConfig()

    assert sys_cfg.environment == "production"
    assert rules_cfg.preserve_fenced_code_blocks is True
    assert thresh_cfg.keep_score_threshold == 0.6
    assert "hi" in patterns_cfg.greetings
    assert store.get("system")["environment"] == "production"


def test_model_store_artifacts() -> None:
    classifier = RoleClassifierModel()
    embedder = LocalEmbeddingModel()
    redundancy = SemanticRedundancyModel()

    preds = classifier.predict_roles(["Explain RAG"])
    embeddings = embedder.encode(["Explain RAG"])
    sim = redundancy.compute_similarity("text a", "text a")

    assert preds[0]["predicted_role"] == "TASK_INTENT"
    assert len(embeddings[0]) == 64
    assert sim == 1.0


def test_data_store_adapters() -> None:
    logs_db = LogsDBAdapter()
    analytics_db = AnalyticsDBAdapter()
    feedback_db = UserFeedbackDBAdapter()
    redis_cache = RedisCacheAdapter()

    logs_db.log_event("OPTIMIZE", {"status": "ok"})
    analytics_db.record_metrics(100, 60, 40.0)
    feedback_db.save_feedback("p1", 5, "Great reduction")
    redis_cache.set("prompt:1", "optimized prompt")

    assert len(logs_db.get_logs()) == 1
    assert redis_cache.get("prompt:1") == "optimized prompt"


def test_observability_and_mlops() -> None:
    metrics = PrometheusMetricsCollector()
    tracer = JaegerPipelineTracer()
    trainer = ModelTrainingPipeline()
    ab_router = ABTestingRouter("exp_v1")

    metrics.inc_counter("optimizations_total")
    with tracer.start_span("step_1_input") as span:
        assert span["status"] == "active"

    res = trainer.run_training_job("s3://datasets/v1.csv")
    variant = ab_router.assign_variant("user_123")

    assert metrics.counters["optimizations_total"] == 1
    assert res["status"] == "completed"
    assert variant in {"variant_a", "variant_b"}
