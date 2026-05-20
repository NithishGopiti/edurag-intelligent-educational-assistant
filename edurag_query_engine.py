TOP_TOPIC_QUERY = '''
SELECT
    topic_name,
    COUNT(*) AS total_queries
FROM student_queries
GROUP BY topic_name
'''
