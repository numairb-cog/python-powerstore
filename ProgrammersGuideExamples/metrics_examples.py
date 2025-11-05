# Copyright: (c) 2025, Dell Technologies

"""Local User Operations"""

# pylint: disable=invalid-name,assignment-from-none,duplicate-code

from ProgrammersGuideExamples.examples_common import create_conn

CONN = create_conn()

print(CONN.metrics.get_performance_metrics(
    entity="performance_metrics_by_appliance", entity_id="A1",
    interval="Five_Sec"))
