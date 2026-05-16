USE ROLE ACCOUNTADMIN;

-- 1. Tworzymy regułę określającą, dokąd wolno wysyłać ruch
CREATE OR REPLACE NETWORK RULE openai_network_rule
  MODE = EGRESS
  TYPE = HOST_PORT
  VALUE_LIST = ('api.openai.com');

-- 2. Tworzymy integrację dostępu zewnętrznego
CREATE OR REPLACE EXTERNAL_ACCESS_INTEGRATION openai_access_integration
  ALLOWED_NETWORK_RULES = (openai_network_rule)
  ENABLED = TRUE;

-- 3. Dajemy uprawnienia roli, która zarządza Twoim Streamlitem (np. SYSADMIN)
GRANT USAGE ON INTEGRATION openai_access_integration TO ROLE SYSADMIN;