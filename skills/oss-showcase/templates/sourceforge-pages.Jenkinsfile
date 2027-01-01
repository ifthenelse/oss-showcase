pipeline {
    agent { label 'linux' }
    options {
        skipDefaultCheckout()
        disableConcurrentBuilds()
        timeout(time: 15, unit: 'MINUTES')
    }
    stages {
        stage('Stage reviewed public files') {
            steps {
                deleteDir()
                checkout scm
                sh '''
                    set -eu
                    test "$(git rev-parse HEAD)" = "$(git rev-parse --verify refs/remotes/origin/$source_branch)"
                    python3 .agents/showcase/validate.py --stage _showcase_site
                '''
                archiveArtifacts artifacts: '_showcase_site/**', fingerprint: true
            }
        }
        stage('Publish to SourceForge Project Web') {
            input { message 'Publish the reviewed website to SourceForge?' }
            steps {
                sshagent(credentials: ['oss-showcase-sourceforge-ssh']) {
                    sh '''
                        set -eu
                        printf '%s' "${OSS_SHOWCASE_SOURCEFORGE_USER:-}" | grep -Eq '^[a-zA-Z0-9_][a-zA-Z0-9_-]*$'
                        rsync -r -e 'ssh -o BatchMode=yes -o StrictHostKeyChecking=yes' _showcase_site/ "${OSS_SHOWCASE_SOURCEFORGE_USER}@web.sourceforge.net:/home/project-web/$sourceforge_project/htdocs/"
                    '''
                }
            }
        }
    }
}
