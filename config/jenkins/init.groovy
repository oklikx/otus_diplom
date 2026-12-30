import hudson.security.FullControlOnceLoggedInAuthorizationStrategy
import hudson.security.HudsonPrivateSecurityRealm
import jenkins.model.Jenkins
import jenkins.model.JenkinsLocationConfiguration
import org.jenkinsci.plugins.workflow.cps.CpsFlowDefinition
import org.jenkinsci.plugins.workflow.job.WorkflowJob

def server = Jenkins.get()
if (!server.isUseSecurity()) {
    def realm = new HudsonPrivateSecurityRealm(false)
    def credentialsFile = new File(server.rootDir, 'secrets/otus-initial-password')
    if (!credentialsFile.exists()) {
        credentialsFile.text = UUID.randomUUID().toString()
    }
    realm.createAccount('otus', credentialsFile.text.trim())
    def access = new FullControlOnceLoggedInAuthorizationStrategy()
    access.setAllowAnonymousRead(false)
    server.setSecurityRealm(realm)
    server.setAuthorizationStrategy(access)
    server.save()
}
def location = JenkinsLocationConfiguration.get()
location.setUrl('http://127.0.0.1:8082/')
location.save()

def job = server.getItem('otus-diplom') ?: server.createProject(WorkflowJob, 'otus-diplom')
def pipeline = new File('/project/Jenkinsfile').getText('UTF-8')
def changed = job.definition?.script != pipeline
job.definition = new CpsFlowDefinition(pipeline, true)
job.save()
if (changed || job.lastBuild == null) {
    job.scheduleBuild2(5)
}
