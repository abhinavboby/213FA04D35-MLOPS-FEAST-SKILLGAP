from datetime import timedelta
from feast import Entity, FeatureView, FeatureService, Field, FileSource
from feast.types import Float32, Int64

student = Entity(name="student", join_keys=["student_id"], description="CSE graduate student")
cse_source = FileSource(name="cse_graduate_source", path="data/cse_graduate_features.parquet", timestamp_field="event_timestamp", created_timestamp_column="created_timestamp")
cse_feature_view = FeatureView(name="cse_graduate_features", entities=[student], ttl=timedelta(days=3650), schema=[
    Field(name="graduation_year", dtype=Int64), Field(name="gender_encoded", dtype=Int64), Field(name="programming_score", dtype=Float32), Field(name="database_score", dtype=Float32), Field(name="problem_solving_score", dtype=Float32), Field(name="communication_score", dtype=Float32), Field(name="cloud_score", dtype=Float32), Field(name="teamwork_score", dtype=Float32), Field(name="aptitude_score", dtype=Float32), Field(name="industry_training_encoded", dtype=Int64), Field(name="internship_encoded", dtype=Int64), Field(name="projects_completed", dtype=Int64), Field(name="industry_requirement_score", dtype=Float32), Field(name="overall_skill_score", dtype=Float32)], source=cse_source, online=True)
cse_feature_service = FeatureService(name="cse_graduate_skill_service", features=[cse_feature_view])
